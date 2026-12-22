"""Запуск: python3 test_solutions.py"""
import unittest
from pathlib import Path
from runpy import run_path


def load(number, name="Solution"):
    file = next(Path(__file__).parent.glob(f"{number:02d}_*.py"))
    return run_path(str(file))[name]


class Interviews(unittest.TestCase):
    def test_lru(self):
        cache = load(1, "LRUCache")(2)
        cache.put(1, 10)
        cache.put(2, 20)
        self.assertEqual(cache.get(1), 10)
        cache.put(3, 30)
        self.assertEqual(cache.get(2), -1)
        cache.put(1, 11)
        cache.put(4, 40)
        self.assertEqual(cache.get(3), -1)
        self.assertEqual(cache.get(1), 11)

    def test_median(self):
        finder = load(2, "MedianFinder")()
        for value, expected in zip([5, 2, 10, 4, -1, 4], [5, 3.5, 5, 4.5, 4, 4]):
            finder.addNum(value)
            self.assertEqual(finder.findMedian(), expected)

    def test_islands(self):
        islands = load(3)().numIslands
        self.assertEqual(islands(list(map(list, ["11000", "11000", "00100", "00011"]))), 3)
        self.assertEqual(islands([["1"] * 300 for _ in range(300)]), 1)
        self.assertEqual(islands([["0"]]), 0)

    def test_ladder(self):
        ladder = load(4)().ladderLength
        words = ["hot", "dot", "dog", "lot", "log", "cog"]
        self.assertEqual(ladder("hit", "cog", words), 5)
        self.assertEqual(ladder("hit", "cog", words[:-1]), 0)
        self.assertEqual(ladder("a", "c", ["c"]), 2)

    def test_courses(self):
        course = load(5)()
        edges = [[1, 0], [2, 1], [3, 2]]
        self.assertTrue(course.canFinish(4, edges))
        self.assertEqual(course.findOrder(4, edges), [0, 1, 2, 3])
        self.assertFalse(course.canFinish(4, edges + [[0, 2]]))

    def test_codec(self):
        codec = load(6, "Codec")()
        for data in ("#", "1,2,#,#,3,4,#,#,5,#,#", "-5,#," * 10000 + "#"):
            self.assertEqual(codec.serialize(codec.deserialize(data)), data)

    def test_merge(self):
        node = load(7, "ListNode")
        def chain(values):
            head = None
            for v in reversed(values):
                head = node(v, head)
            return head

        merge = load(7)().mergeKLists
        current = merge([chain([1, 4, 5]), chain([1, 3, 4]), None, chain([2, 6])])
        result = []
        while current:
            result.append(current.val)
            current = current.next
        self.assertEqual(result, [1, 1, 2, 3, 4, 4, 5, 6])
        self.assertIsNone(merge([]))

    def test_rain(self):
        trap = load(8)().trap
        self.assertEqual(trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]), 6)
        self.assertEqual(trap([4, 2, 0, 3, 2, 5]), 9)
        self.assertEqual(trap([1, 2, 3]), 0)

    def test_words(self):
        can = load(9)().wordBreak
        self.assertTrue(can("leetcode", ["leet", "code"]))
        self.assertTrue(can("applepenapple", ["apple", "pen"]))
        self.assertFalse(can("catsandog", ["cats", "dog", "sand", "and", "cat"]))

    def test_search(self):
        search = load(10)().search
        values = list(range(20))
        for i in range(len(values)):
            rotated = values[i:] + values[:i]
            for j, target in enumerate(rotated):
                self.assertEqual(search(rotated, target), j)
            self.assertEqual(search(rotated, -1), -1)

    def test_rooms(self):
        rooms = load(11)().minMeetingRooms
        self.assertEqual(rooms([[0, 30], [5, 10], [15, 20]]), 2)
        self.assertEqual(rooms([[7, 10], [2, 4]]), 1)
        self.assertEqual(rooms([[0, 1], [1, 2]]), 1)

    def test_product(self):
        product = load(12)().productExceptSelf
        self.assertEqual(product([1, 2, 3, 4]), [24, 12, 8, 6])
        self.assertEqual(product([-1, 1, 0, -3, 3]), [0, 0, 9, 0, 0])
        self.assertEqual(product([0, 0, 2]), [0, 0, 0])

    def test_accounts(self):
        merge = load(13)().accountsMerge
        accounts = [["A", "a", "b"], ["A", "c", "d"], ["A", "b", "c"], ["A", "e"]]
        self.assertEqual(sorted(merge(accounts)), [["A", "a", "b", "c", "d"], ["A", "e"]])

    def test_combinations(self):
        combine = load(14)().combinationSum
        self.assertEqual(combine([2, 3, 6, 7], 7), [[2, 2, 3], [7]])
        self.assertEqual(combine([5, 3, 2], 8), [[2, 2, 2, 2], [2, 3, 3], [3, 5]])
        self.assertEqual(combine([2], 1), [])

    def test_single(self):
        single = load(15)().singleNumber
        self.assertEqual(single([2, 2, 3, 2]), 3)
        self.assertEqual(single([0, 1, 0, 1, 0, 1, 99]), 99)
        self.assertEqual(single([-2, -2, -2, -7]), -7)


if __name__ == "__main__":
    unittest.main()
