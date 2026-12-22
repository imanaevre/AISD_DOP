from collections import defaultdict


class Solution:
    def accountsMerge(self, accounts):
        parent = list(range(len(accounts)))
        size = [1] * len(accounts)

        def find(i):
            while i != parent[i]:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        def union(i, j):
            i, j = find(i), find(j)
            if i == j:
                return
            if size[i] < size[j]:
                i, j = j, i
            parent[j] = i
            size[i] += size[j]

        owner = {}
        for i, account in enumerate(accounts):
            for email in account[1:]:
                union(i, owner.setdefault(email, i))

        groups = defaultdict(list)
        for email, i in owner.items():
            groups[find(i)].append(email)
        return [[accounts[i][0], *sorted(emails)] for i, emails in groups.items()]
