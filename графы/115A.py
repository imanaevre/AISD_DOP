# Минимальное число групп равно высоте леса подчинения.
import sys

read = sys.stdin.buffer.readline
n = int(read())
children = [[] for _ in range(n + 1)]
stack = []
for employee in range(1, n + 1):
    boss = int(read())
    if boss == -1:
        stack.append((employee, 1))
    else:
        children[boss].append(employee)

height = 0
while stack:
    node, depth = stack.pop()
    height = max(height, depth)
    for child in children[node]:
        stack.append((child, depth + 1))
print(height)
