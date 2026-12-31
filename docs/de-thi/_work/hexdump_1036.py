d = "/home/judge/onlinejudge/judge/data/1036"
for i in range(15):
    inp = open(f"{d}/{i}.in", "rb").read()
    out = open(f"{d}/{i}.out", "rb").read()
    print(f"=== {i}: in {len(inp)} bytes, out {len(out)} bytes")
    if len(out) < 60:
        print("  in :", repr(inp))
        print("  out:", repr(out))
    else:
        print("  in tail:", repr(inp[-40:]))
        print("  out tail:", repr(out[-40:]))
    # line endings check
    print("  in CRLF:", b"\r\n" in inp, "out CRLF:", b"\r\n" in out)
