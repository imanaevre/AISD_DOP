n, budget = map(int, input().split())
books = list(map(int, input().split()))
left = total = best = 0
for right, minutes in enumerate(books):
    total += minutes
    while total > budget:
        total -= books[left]
        left += 1
    best = max(best, right - left + 1)
print(best)
