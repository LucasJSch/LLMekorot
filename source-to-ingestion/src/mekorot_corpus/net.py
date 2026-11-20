from __future__ import annotations

import time
import urllib.error
import urllib.request
from dataclasses import dataclass


@dataclass(frozen=True)
class Downloaded:
    body: bytes
    etag: str | None
    last_modified: str | None
    content_type: str | None


def fetch(url: str, *, attempts: int = 3, timeout: float = 60.0) -> Downloaded:
    headers = {"User-Agent": "mekorot-corpus/0.1 (+local corpus preparation)"}
    last_error: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            request = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return Downloaded(
                    body=response.read(),
                    etag=response.headers.get("ETag"),
                    last_modified=response.headers.get("Last-Modified"),
                    content_type=response.headers.get("Content-Type"),
                )
        except (urllib.error.URLError, TimeoutError) as exc:
            last_error = exc
            if attempt < attempts:
                time.sleep(min(2 ** (attempt - 1), 4))
    raise RuntimeError(f"failed to download {url}: {last_error}") from last_error

