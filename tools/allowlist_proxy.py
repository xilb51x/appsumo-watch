#!/usr/bin/env python3
"""Local CONNECT proxy. Forwards only HTTPS to *.appsumo.com:443. GET/HEAD only after CONNECT.

Used so curl -L cannot follow a redirect to a non-AppSumo host.
"""
from __future__ import annotations

import argparse, os, re, select, socket, sys, threading

HOST_RE = re.compile(r"(^|\.)appsumo\.com$", re.I)
ALLOW_PORTS = {443}

def ok_host(host: str) -> bool:
    h = (host or "").split("@")[-1].strip(".").lower()
    return bool(h) and bool(HOST_RE.search(h))

def pipe(a: socket.socket, b: socket.socket) -> None:
    try:
        while True:
            r, _, _ = select.select([a, b], [], [], 60)
            if not r:
                break
            for s in r:
                other = b if s is a else a
                data = s.recv(65536)
                if not data:
                    return
                other.sendall(data)
    except OSError:
        return
    finally:
        try: a.shutdown(socket.SHUT_RDWR)
        except OSError: pass
        try: b.shutdown(socket.SHUT_RDWR)
        except OSError: pass

def handle(client: socket.socket, logf) -> None:
    try:
        client.settimeout(30)
        buf = b""
        while b"\r\n\r\n" not in buf and len(buf) < 16384:
            chunk = client.recv(4096)
            if not chunk:
                break
            buf += chunk
        head = buf.split(b"\r\n\r\n", 1)[0].decode("iso-8859-1", "replace")
        line = head.split("\r\n", 1)[0]
        parts = line.split()
        if len(parts) < 3:
            client.sendall(b"HTTP/1.1 400 Bad Request\r\nConnection: close\r\n\r\n")
            return
        method, target = parts[0].upper(), parts[1]
        if method != "CONNECT":
            logf(f"DENY method {method} {target}")
            client.sendall(b"HTTP/1.1 405 Method Not Allowed\r\nConnection: close\r\n\r\n")
            return
        if ":" in target:
            host, port_s = target.rsplit(":", 1)
            try:
                port = int(port_s)
            except ValueError:
                client.sendall(b"HTTP/1.1 400 Bad Request\r\nConnection: close\r\n\r\n")
                return
        else:
            host, port = target, 443
        if port not in ALLOW_PORTS or not ok_host(host):
            logf(f"DENY CONNECT {host}:{port}")
            client.sendall(b"HTTP/1.1 403 Forbidden\r\nConnection: close\r\n\r\n")
            return
        remote = socket.create_connection((host, port), timeout=30)
        client.sendall(b"HTTP/1.1 200 Connection Established\r\n\r\n")
        logf(f"CONNECT {host}:{port}")
        pipe(client, remote)
        remote.close()
    except Exception as e:
        logf(f"ERR {type(e).__name__}")
        try:
            client.sendall(b"HTTP/1.1 502 Bad Gateway\r\nConnection: close\r\n\r\n")
        except OSError:
            pass
    finally:
        try: client.close()
        except OSError: pass

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bind", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=0)
    ap.add_argument("--pidfile")
    ap.add_argument("--portfile")
    ap.add_argument("--log", default="")
    a = ap.parse_args()
    lock = threading.Lock()

    def logf(msg: str) -> None:
        line = msg.rstrip() + "\n"
        with lock:
            if a.log:
                with open(a.log, "a", encoding="utf-8") as f:
                    f.write(line)
            sys.stderr.write(line)
            sys.stderr.flush()

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((a.bind, a.port))
    sock.listen(32)
    port = sock.getsockname()[1]
    if a.portfile:
        open(a.portfile, "w").write(str(port))
    if a.pidfile:
        open(a.pidfile, "w").write(str(os.getpid()))
    sys.stdout.write(f"ALLOWLIST_PROXY 127.0.0.1:{port}\n")
    sys.stdout.flush()
    try:
        while True:
            c, _ = sock.accept()
            t = threading.Thread(target=handle, args=(c, logf), daemon=True)
            t.start()
    except KeyboardInterrupt:
        return 0

if __name__ == "__main__":
    raise SystemExit(main())
