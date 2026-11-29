FROM python:3.12-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    HOME=/data \
    CODEBUDDY_PROXY_HOST=0.0.0.0 \
    CODEBUDDY_PROXY_PORT=8787 \
    CODEBUDDY_ENDPOINT=https://copilot.tencent.com \
    CODEBUDDY_PLATFORM=VSCode \
    CODEBUDDY_SESSION_FILE=/data/.codebuddy-session.json \
    CODEBUDDY_PROXY_LOG_FILE=/data/logs/proxy.jsonl

WORKDIR /app

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates \
    && rm -rf /var/lib/apt/lists/* \
    && groupadd --gid 10001 proxy \
    && useradd --uid 10001 --gid proxy --create-home --home-dir /data --shell /usr/sbin/nologin proxy \
    && mkdir -p /app/server /app/docker /data/logs \
    && chown -R 10001:10001 /data

COPY server/codebuddy_proxy.py server/codebuddy_client_demo.py server/dsml_parser.py /app/server/
COPY server/desensitize.py server/responses_adapter.py server/responses_projection.py /app/server/
COPY server/projection_metadata.py server/anthropic_adapter.py server/extract_device_token.py /app/server/
COPY docker/entrypoint.py docker/login.py /app/docker/

RUN python -m pip install --no-cache-dir --upgrade pip \
    && python -m pip install --no-cache-dir \
        "fastapi>=0.104.0,<1" \
        "uvicorn>=0.24.0,<1" \
        "httpx[socks]>=0.25.0,<1" \
        "requests>=2.31.0,<3"

USER 10001:10001

VOLUME ["/data"]
EXPOSE 8787

HEALTHCHECK --interval=30s --timeout=5s --start-period=15m --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8787/health', timeout=3).read()"

ENTRYPOINT ["python", "/app/docker/entrypoint.py"]
