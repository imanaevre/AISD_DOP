class Solution:
    def wordBreak(self, s, wordDict):
        # Из каждой достижимой позиции идём по префиксному дереву.
        root = {}
        for word in wordDict:
            node = root
            for ch in word:
                node = node.setdefault(ch, {})
            node[None] = True
        reachable = [True] + [False] * len(s)
        for start in range(len(s)):
            if not reachable[start]:
                continue
            node = root
            for i in range(start, len(s)):
                node = node.get(s[i])
                if node is None:
                    break
                if None in node:
                    reachable[i + 1] = True
        return reachable[-1]
