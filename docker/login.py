#!/usr/bin/env python3
"""Force a browser SSO login and persist the session in /data."""

from __future__ import annotations

import os
import sys
from pathlib import Path


SERVER_DIR = Path("/app/server")
sys.path.insert(0, str(SERVER_DIR))

from codebuddy_client_demo import CodeBuddyClient  # noqa: E402


def main() -> None:
    endpoint = os.environ.get("CODEBUDDY_ENDPOINT", "https://copilot.tencent.com")
    platform = os.environ.get("CODEBUDDY_PLATFORM", "VSCode")
    session_file = Path(
        os.environ.get("CODEBUDDY_SESSION_FILE", "/data/.codebuddy-session.json")
    )
    timeout = int(os.environ.get("CODEBUDDY_LOGIN_TIMEOUT_SECONDS", "900"))

    client = CodeBuddyClient(
        endpoint=endpoint,
        platform=platform,
        session_file=session_file,
    )
    client.login(open_browser=False, timeout=timeout)


if __name__ == "__main__":
    main()
