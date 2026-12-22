n = int(input())
f = [0] + list(map(int, input().split()))

# По условию петель нет, поэтому возврат за три шага означает цикл длины 3.
print("YES" if any(f[f[f[i]]] == i for i in range(1, n + 1)) else "NO")
