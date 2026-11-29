#!/usr/bin/env python3
"""Authenticate from the persistent volume, then start the API proxy."""

from __future__ import annotations

import os
import sys
from pathlib import Path


APP_ROOT = Path("/app")
SERVER_DIR = APP_ROOT / "server"
sys.path.insert(0, str(SERVER_DIR))

from codebuddy_client_demo import CodeBuddyClient  # noqa: E402


def main() -> None:
    endpoint = os.environ.get("CODEBUDDY_ENDPOINT", "https://copilot.tencent.com")
    platform = os.environ.get("CODEBUDDY_PLATFORM", "VSCode")
    session_file = Path(
        os.environ.get("CODEBUDDY_SESSION_FILE", "/data/.codebuddy-session.json")
    )

    client = CodeBuddyClient(
        endpoint=endpoint,
        platform=platform,
        session_file=session_file,
    )
    client.ensure_authenticated(open_browser=False)

    proxy_script = SERVER_DIR / "codebuddy_proxy.py"
    command = [
        sys.executable,
        str(proxy_script),
        "--host",
        os.environ.get("CODEBUDDY_PROXY_HOST", "0.0.0.0"),
        "--port",
        os.environ.get("CODEBUDDY_PROXY_PORT", "8787"),
        "--endpoint",
        endpoint,
        "--platform",
        platform,
        "--session-file",
        str(session_file),
        "--log-file",
        os.environ.get("CODEBUDDY_PROXY_LOG_FILE", "/data/logs/proxy.jsonl"),
    ]
    os.execv(sys.executable, command)


if __name__ == "__main__":
    main()
