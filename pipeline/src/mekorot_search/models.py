"""Local-only official checkpoint adapters; heavyweight imports are optional."""
import gc
import json
import os
import time
from pathlib import Path

from .preparation import write_json

MODELS = {'bge-m3': 'BAAI/bge-m3', 'qwen3-embedding-0.6B': 'Qwen/Qwen3-Embedding-0.6B',
          'e5-large': 'intfloat/multilingual-e5-large'}
INSTRUCTION = 'Retrieve original Hebrew or Aramaic Torah passages that answer the study question.'


def model_root():
    return Path(os.getenv('MEKOROT_MODEL_DIR', '.local/models')).resolve()


def format_input(model, text, query=False):
    if model not in MODELS:
        raise ValueError('unknown embedding model')
    if model == 'e5-large':
        return ('query: ' if query else 'passage: ') + text
    if model == 'qwen3-embedding-0.6B' and query:
        return f'Instruct: {INSTRUCTION}\nQuery: {text}'
    return text


def provision():
    from huggingface_hub import HfApi, snapshot_download
    manifest = {}
    for alias, repository in MODELS.items():
        info = HfApi().model_info(repository)
        revision = info.sha
        path = model_root() / alias / revision
        weights = '*.safetensors' if any(s.rfilename.endswith('.safetensors') for s in info.siblings) else 'pytorch_model*.bin'
        snapshot_download(repository, revision=revision, local_dir=path,
                          allow_patterns=['*.json', weights, '*.model', 'tokenizer*', '*.txt'])
        if not list(path.glob(weights)):
            raise RuntimeError(f'model weights missing for {alias}')
        manifest[alias] = {'repository': repository, 'revision': revision, 'path': str(path)}
    write_json(model_root() / 'manifest.json', manifest)
    return manifest


def manifest():
    path = model_root() / 'manifest.json'
    if not path.exists():
        raise RuntimeError('embedding models are not provisioned; run mekorot retrieval provision')
    result = json.loads(path.read_text())
    if set(result) != set(MODELS):
        raise RuntimeError('incomplete embedding model manifest')
    return result


class TokenBudget:
    def __init__(self):
        from transformers import AutoTokenizer
        self.manifest = manifest()
        self.tokenizers = {alias: AutoTokenizer.from_pretrained(info['path'], local_files_only=True)
                           for alias, info in self.manifest.items()}

    def fits(self, text, limit=480):
        return all(len(tokenizer.encode(format_input(alias, text), add_special_tokens=True)) <= limit
                   for alias, tokenizer in self.tokenizers.items())


def pool_hidden(torch, alias, hidden, mask):
    if alias == 'bge-m3':
        pooled = hidden[:, 0]
    elif alias == 'e5-large':
        pooled = (hidden * mask.unsqueeze(-1)).sum(dim=1) / mask.sum(dim=1).unsqueeze(-1)
    else:
        positions = torch.arange(mask.shape[1], device=mask.device).expand_as(mask)
        last = positions.masked_fill(mask == 0, -1).max(dim=1).values
        pooled = hidden[torch.arange(hidden.shape[0], device=hidden.device), last]
    return torch.nn.functional.normalize(pooled.float(), p=2, dim=1)


class Encoder:
    def __init__(self, device='cuda'):
        if device not in {'cuda', 'cpu'}:
            raise ValueError('device must be cuda or cpu')
        self.device, self.alias, self.model, self.tokenizer = device, None, None, None
        self.info = manifest()

    def unload(self):
        self.model = self.tokenizer = self.alias = None
        gc.collect()
        import torch
        if torch.cuda.is_available():
            torch.cuda.empty_cache()

    def encode(self, alias, texts, query=False):
        import torch
        from transformers import AutoModel, AutoTokenizer
        if alias not in MODELS or not texts or any(not isinstance(t, str) or not t.strip() for t in texts):
            raise ValueError('invalid embedding request')
        if self.device == 'cuda' and not torch.cuda.is_available():
            raise RuntimeError('CUDA unavailable; CPU requires explicit --device cpu')
        started = time.monotonic()
        cold = self.alias != alias
        if cold:
            self.unload()
            entry = self.info[alias]
            self.tokenizer = AutoTokenizer.from_pretrained(entry['path'], local_files_only=True)
            self.model = AutoModel.from_pretrained(entry['path'], local_files_only=True,
                                                  torch_dtype=torch.float16 if self.device == 'cuda' else torch.float32).to(self.device).eval()
            self.alias = alias
        load_seconds = time.monotonic() - started if cold else 0
        formatted = [format_input(alias, t, query) for t in texts]
        limit = 512 if alias == 'e5-large' else 8192 if alias == 'bge-m3' else 32768
        if any(len(self.tokenizer.encode(t, add_special_tokens=True)) > limit for t in formatted):
            raise ValueError('embedding input exceeds model limit; truncation forbidden')
        if self.device == 'cuda':
            torch.cuda.reset_peak_memory_stats()
        vectors, offset, batch = [], 0, 4
        while offset < len(texts):
            inputs = output = None
            try:
                with torch.inference_mode():
                    inputs = self.tokenizer(formatted[offset:offset+batch], padding=True, truncation=False, return_tensors='pt').to(self.device)
                    output = self.model(**inputs).last_hidden_state
                    vectors.extend(pool_hidden(torch, alias, output, inputs['attention_mask']).cpu().tolist())
                    del output, inputs
                offset += batch
            except torch.cuda.OutOfMemoryError:
                inputs = output = None
                if batch == 1:
                    raise RuntimeError('GPU memory exhausted at batch size one')
                batch = max(1, batch // 2)
                gc.collect()
                torch.cuda.empty_cache()
        return {'vectors': vectors, 'model': alias, 'revision': self.info[alias]['revision'],
                'device': self.device, 'load_seconds': load_seconds,
                'seconds': time.monotonic()-started,
                'peak_memory_bytes': torch.cuda.max_memory_allocated() if self.device == 'cuda' else None}
