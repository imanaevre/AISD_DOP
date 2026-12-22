from string import ascii_lowercase


class Solution:
    def ladderLength(self, beginWord, endWord, wordList):
        unseen = set(wordList)
        if endWord not in unseen:
            return 0
        if beginWord == endWord:
            return 1
        front, back = {beginWord}, {endWord}
        unseen -= front | back
        length = 1
        while front and back:
            # Расширяем меньший из двух фронтов поиска.
            if len(front) > len(back):
                front, back = back, front
            following = set()
            for word in front:
                for i in range(len(word)):
                    prefix, suffix = word[:i], word[i + 1:]
                    for char in ascii_lowercase:
                        candidate = prefix + char + suffix
                        if candidate in back:
                            return length + 1
                        if candidate in unseen:
                            unseen.remove(candidate)
                            following.add(candidate)
            front = following
            length += 1
        return 0
