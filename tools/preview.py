"""Live preview of the student site on your own computer.

Run:  python tools/preview.py
Then open http://localhost:8000 in your browser.

It builds the site, then watches the project. Whenever you save a file, it
builds again. Refresh the browser to see the change. If a lesson file has a
mistake, it prints what's wrong and keeps showing the last good build.
Press Ctrl+C to stop.

Each build goes into a new folder outside OneDrive, so Windows and OneDrive
never block it. Nothing is published: this is only on your computer.
"""
import functools
import os
import shutil
import socket
import subprocess
import sys
import tempfile
import threading
import time
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SRC = Path(__file__).resolve().parent.parent
PORT = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
WORK = Path(tempfile.gettempdir()) / f"y9-site-preview-{PORT}"
SKIP_DIRS = {"dist", "_site", "private", ".git", "__pycache__", ".claude", ".vscode"}

current = None  # folder of the last good build


def snapshot():
    """Every source file and when it last changed."""
    stamps = {}
    for root, dirs, files in os.walk(SRC):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for name in files:
            if name.endswith(".zip"):
                continue
            p = os.path.join(root, name)
            try:
                stamps[p] = os.stat(p).st_mtime
            except OSError:
                pass
    return stamps


def build():
    global current
    out = WORK / f"build-{int(time.time() * 1000)}"
    result = subprocess.run([sys.executable, str(SRC / "build.py"), str(out)],
                            capture_output=True, text=True)
    when = time.strftime("%H:%M:%S")
    if result.returncode == 0:
        old, current = current, out
        print(f"[{when}] Built. Refresh your browser.", flush=True)
        if old:
            shutil.rmtree(old, ignore_errors=True)
    else:
        print(f"[{when}] Build stopped. Still showing the last good build.\n"
              f"{result.stdout}{result.stderr}", flush=True)
        shutil.rmtree(out, ignore_errors=True)


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(current), **kwargs)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")  # always show the newest build
        super().end_headers()

    def log_message(self, *args):
        pass  # keep the output to build messages only


class Server(ThreadingHTTPServer):
    """Refuses to start if the port is taken. (Windows otherwise lets two programs share one.)"""
    allow_reuse_address = os.name != "nt"

    def server_bind(self):
        if os.name == "nt":
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_EXCLUSIVEADDRUSE, 1)
        super().server_bind()


def main():
    # Claim the port first, so a second copy never touches the first one's files.
    try:
        server = Server(("localhost", PORT), Handler)
    except OSError:
        print(f"Port {PORT} is already in use: a preview is probably already running. "
              f"Open http://localhost:{PORT}, or stop the other one and try again.")
        sys.exit(1)
    shutil.rmtree(WORK, ignore_errors=True)
    WORK.mkdir(parents=True)
    build()
    if current is None:
        print("The first build failed. Fix the problem above and run this again.")
        sys.exit(1)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    print(f"Preview running at http://localhost:{PORT}  (Ctrl+C to stop)", flush=True)
    seen = snapshot()
    try:
        while True:
            time.sleep(1)
            now = snapshot()
            if now != seen:
                time.sleep(0.5)  # let the editor finish saving
                seen = snapshot()
                build()
    except KeyboardInterrupt:
        server.shutdown()
        shutil.rmtree(WORK, ignore_errors=True)


if __name__ == "__main__":
    main()
