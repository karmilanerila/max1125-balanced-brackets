import os

# Keep only bracket bytes and newlines; delete every other byte value.
_DELETE = bytes(b for b in range(256) if b not in b"()[]{}\n")
_OPEN = {40: 41, 91: 93, 123: 125}  # ( -> ), [ -> ], { -> }


def solve(data):
    if not data:
        return b""
    lines = data.translate(None, _DELETE).split(b"\n")
    if data.endswith(b"\n"):
        lines.pop()
    out = []
    for line in lines:
        stack = []
        ok = True
        for b in line:
            closer = _OPEN.get(b)
            if closer is not None:
                stack.append(closer)
            elif not stack or stack.pop() != b:
                ok = False
                break
        out.append(b"true" if ok and not stack else b"false")
    return b"\n".join(out) + b"\n"


def main():
    names = [n for n in os.listdir("/input") if n.endswith(".in")]
    name = sorted(names)[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", name[:-3] + ".out"), "wb") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
