import sys

read = sys.stdin.buffer.readline
used = {}
answers = []
for _ in range(int(read())):
    name = read().strip()
    suffix = used.get(name, 0)
    answers.append(name + str(suffix).encode() if suffix else b"OK")
    used[name] = suffix + 1

sys.stdout.buffer.write(b"\n".join(answers))
