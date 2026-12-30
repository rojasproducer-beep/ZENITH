import json
import socket
from pathlib import Path
import argparse

SESSION_FILE = Path("C:/Users/TYG3R/AppData/Local/Higgsfield/Blender/Data/mcp/bridge-9876.json")


def load_session(path: Path):
    data = json.loads(path.read_text(encoding="utf-8"))
    return data["port"], data["secret"]


def send_execute(code: str, strict_json: bool = True):
    port, secret = load_session(SESSION_FILE)
    req = {
        "type": "execute",
        "secret": secret,
        "strict_json": strict_json,
        "code": code,
    }
    payload = (json.dumps(req) + "\0").encode("utf-8")
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(15)
    s.connect(("127.0.0.1", int(port)))
    s.sendall(payload)

    buf = bytearray()
    while True:
        b = s.recv(4096)
        if not b:
            break
        z = b.find(b"\0")
        if z >= 0:
            buf.extend(b[:z])
            break
        buf.extend(b)
    s.close()
    if not buf:
        raise RuntimeError("No response from MCP bridge")
    return json.loads(buf.decode("utf-8", errors="replace"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("code_file")
    ap.add_argument("--strict-json", action="store_true", default=True)
    args = ap.parse_args()

    code = Path(args.code_file).read_text(encoding="utf-8")
    resp = send_execute(code, strict_json=args.strict_json)
    print(json.dumps(resp, indent=2))


if __name__ == "__main__":
    main()
