import sys
from itertools import accumulate

read = sys.stdin.buffer.readline
n = int(read())
values = list(map(int, read().split()))
prefix = [list(accumulate(a, initial=0)) for a in (values, sorted(values))]
answers = []
for _ in range(int(read())):
    kind, left, right = map(int, read().split())
    sums = prefix[kind - 1]
    answers.append(str(sums[right] - sums[left - 1]))
print("\n".join(answers))
