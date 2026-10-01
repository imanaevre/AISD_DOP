n = int(input())

# Создаем список руководителей (1-индексация)
p = [0] * (n + 1)
for i in range(1, n + 1):
    p[i] = int(input())


max_len = 0

# Для каждого сотрудника считаем длину цепочки до самого главного
for i in range(1, n + 1):
    cur_len = 0
    curr = i

    while curr != -1:
        cur_len += 1
        curr = p[curr]

    if cur_len > max_len:
        max_len = cur_len

print(max_len)