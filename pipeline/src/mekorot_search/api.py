import logging
import time
import uuid

import psycopg
from fastapi import FastAPI, HTTPException, Query, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from . import core

app = FastAPI(title='Mekorot Search', version='0.1.0')
log = logging.getLogger('mekorot_search')


class SearchResponse(BaseModel):
    snapshot: str
    ranking: str
    results: list[dict]


@app.middleware('http')
async def access_log(request: Request, call_next):
    start = time.monotonic()
    rid = uuid.uuid4().hex
    response = await call_next(request)
    response.headers['X-Request-ID'] = rid
    log.info('request_id=%s path=%s status=%s duration_ms=%.1f', rid, request.url.path,
             response.status_code, (time.monotonic()-start)*1000)
    return response


@app.exception_handler(psycopg.Error)
async def database_unavailable(request, exc):
    return JSONResponse(status_code=503, content={'detail': 'database unavailable'})


@app.exception_handler(RuntimeError)
async def index_unavailable(request, exc):
    return JSONResponse(status_code=503, content={'detail': str(exc)})


@app.get('/api/search', response_model=SearchResponse)
def search(q: str = Query(min_length=1, max_length=500), mode: str = 'all_terms',
           limit: int = Query(10, ge=1, le=50), offset: int = Query(0, ge=0),
           corpus: str | None = None, work: str | None = None, unit_type: str | None = None):
    try:
        return core.search(q, mode, limit, offset, corpus, work, unit_type)
    except ValueError as exc:
        raise HTTPException(422, str(exc)) from exc


@app.get('/api/units/{identifier}')
def unit(identifier: str, snapshot: str | None = None):
    result = core.get_unit(identifier, snapshot)
    if result is None:
        raise HTTPException(404, 'unit not found')
    return result


@app.get('/api/works')
def works():
    return core.works()


@app.get('/api/status')
def status():
    try:
        return core.status()
    except (RuntimeError, psycopg.Error):
        return JSONResponse(status_code=503, content={'ready': False})
