class Solution:
    def combinationSum(self, candidates, target):
        numbers = sorted(candidates)
        answers = []
        path = []

        def search(start, remaining):
            if remaining == 0:
                answers.append(path.copy())
                return
            for i in range(start, len(numbers)):
                if numbers[i] > remaining:
                    break
                path.append(numbers[i])
                # Можно повторить текущее число, но нельзя вернуться к меньшему.
                search(i, remaining - numbers[i])
                path.pop()

        search(0, target)
        return answers
