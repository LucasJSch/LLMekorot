"""Loopback embedding service. Run separately from the lightweight search API."""
import os
import threading

import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .generation import gpu_lock
from .models import Encoder, MODELS


def worker_url():
    return os.getenv('MEKOROT_EMBED_URL', 'http://127.0.0.1:8001')


def request_embeddings(model, texts, query=False):
    try:
        response = httpx.post(worker_url() + '/embed', json={'model': model, 'texts': texts, 'query': query}, timeout=300)
        if response.status_code == 422:
            raise ValueError(response.text)
        response.raise_for_status()
        return response.json()
    except httpx.HTTPError as exc:
        raise RuntimeError(f'embedding worker unavailable: {exc}') from exc


def unload_worker():
    try:
        response = httpx.post(worker_url() + '/unload', timeout=300)
        response.raise_for_status()
    except httpx.ConnectError:
        return  # A stopped worker cannot retain our model in GPU memory.


class EmbedRequest(BaseModel):
    model: str
    texts: list[str] = Field(min_length=1, max_length=128)
    query: bool = False


def create_worker(device='cuda'):
    app = FastAPI(title='Mekorot local embedding worker')
    encoder = Encoder(device)
    mutex = threading.Lock()

    @app.get('/health')
    def health():
        import torch
        return {'ready': device == 'cpu' or torch.cuda.is_available(), 'device': device,
                'loaded_model': encoder.alias, 'models': encoder.info}

    @app.post('/unload')
    def unload():
        with mutex:
            encoder.unload()
        return {'unloaded': True}

    @app.post('/embed')
    def embed(body: EmbedRequest):
        if body.model not in MODELS:
            raise HTTPException(422, 'unknown embedding model')
        try:
            # Lock order matters: generation owns the file lock before calling /unload.
            with gpu_lock(blocking=False), mutex:
                return encoder.encode(body.model, body.texts, body.query)
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc
        except RuntimeError as exc:
            raise HTTPException(503, str(exc)) from exc

    return app
