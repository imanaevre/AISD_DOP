# Алгоритмы и структуры данных на Python

37 задач в пяти папках. Для запуска достаточно Python 3.10+ и стандартной библиотеки.

| Раздел | Задач | Содержание |
|---|---:|---|
| [Графы](графы/) | 11 | Остов, компоненты сильной связности, кратчайшие пути, случайное блуждание |
| [Многопоточность](многопоточность/) | 3 | Массив, умножение матриц и сегментированное решето |
| [Структуры данных](структуры%20данных/) | 4 | Префиксные суммы, скользящее окно, деревья |
| [Хэши](хэши/) | 4 | Словари и двойное полиномиальное хеширование |
| [Задачи с собесов](задачи%20с%20собесов/) | 15 | От LRU-кэша до битовых масок |

## Запуск

Программы Codeforces читают данные из стандартного ввода. В файлах с собеседований реализованы классы и методы, которые используются в тестах.

```bash
python3 графы/20C.py < input.txt
python3 "задачи с собесов/test_solutions.py"
python3 многопоточность/benchmark.py --threads 1 2 4 8 --repeat 3
```

Для Random Walk нужен CPython с быстрым модулем `decimal`. [Результаты замеров](многопоточность/README.md) приведены в миллисекундах.

## Codeforces

В таблицах есть ссылки на условия, исходный код и посылки [imanaevre](https://codeforces.com/profile/imanaevre).

### Графы

| Задача | Решение | Проверка |
|---|---|---|
| [Shichikuji and Power Grid](https://codeforces.com/problemset/problem/1245/D) | [1245D.py](графы/1245D.py) | [OK · 1515 мс](https://codeforces.com/problemset/submission/1245/403294738) |
| [Fox And Names](https://codeforces.com/problemset/problem/510/C) | [510C.py](графы/510C.py) | [OK · 78 мс](https://codeforces.com/problemset/submission/510/403294704) |
| [Checkposts](https://codeforces.com/problemset/problem/427/C) | [427C.py](графы/427C.py) | [OK · 859 мс](https://codeforces.com/problemset/submission/427/403294715) |
| [Reachability from the Capital](https://codeforces.com/problemset/problem/999/E) | [999E.py](графы/999E.py) | [OK · 78 мс](https://codeforces.com/problemset/submission/999/403294727) |
| [Random Walk](https://codeforces.com/gym/106328/problem/F) | [106328F.py](графы/106328F.py) | [OK · 1718 мс](https://codeforces.com/gym/106328/submission/403294828) |
| [Suggested Friends](https://codeforces.com/problemset/problem/245/G) | [245G.py](графы/245G.py) | [OK · 624 мс](https://codeforces.com/problemset/submission/245/403294761) |

### Повторение графов

| Задача | Решение | Проверка |
|---|---|---|
| [Party](https://codeforces.com/problemset/problem/115/A) | [115A.py](графы/115A.py) | [OK · 124 мс](https://codeforces.com/problemset/submission/115/403294516) |
| [Love Triangle](https://codeforces.com/problemset/problem/939/A) | [939A.py](графы/939A.py) | [OK · 46 мс](https://codeforces.com/problemset/submission/939/403294608) |
| [Kefa and Park](https://codeforces.com/problemset/problem/580/C) | [580C.py](графы/580C.py) | [OK · 296 мс](https://codeforces.com/problemset/submission/580/403294633) |
| [Cover it!](https://codeforces.com/problemset/problem/1176/E) | [1176E.py](графы/1176E.py) | [OK · 1250 мс](https://codeforces.com/problemset/submission/1176/403294684) |
| [Dijkstra?](https://codeforces.com/problemset/problem/20/C) | [20C.py](графы/20C.py) | [OK · 468 мс](https://codeforces.com/problemset/submission/20/403294664) |

### Структуры данных

| Задача | Решение | Проверка |
|---|---|---|
| [Kuriyama Mirai's Stones](https://codeforces.com/problemset/problem/433/B) | [433B.py](структуры%20данных/433B.py) | [OK · 171 мс](https://codeforces.com/problemset/submission/433/403295013) |
| [Books](https://codeforces.com/problemset/problem/279/B) | [279B.py](структуры%20данных/279B.py) | [OK · 218 мс](https://codeforces.com/problemset/submission/279/403295026) |
| [Xenia and Bit Operations](https://codeforces.com/problemset/problem/339/D) | [339D.py](структуры%20данных/339D.py) | [OK · 280 мс](https://codeforces.com/problemset/submission/339/403294996) |
| [Intersection of Permutations](https://codeforces.com/problemset/problem/1093/E) | [1093E.py](структуры%20данных/1093E.py) | [OK · 1234 мс](https://codeforces.com/problemset/submission/1093/403294973) |

Для 1093E на Codeforces отправлен вариант с двумерным деревом Фенвика по блокам. [Учебный вариант с KD-деревом](структуры%20данных/1093E_kdtree.py) проверен локально на тех же операциях.

### Хэши

| Задача | Решение | Проверка |
|---|---|---|
| [Registration System](https://codeforces.com/problemset/problem/4/C) | [4C.py](хэши/4C.py) | [OK · 186 мс](https://codeforces.com/problemset/submission/4/403295039) |
| [Same Differences](https://codeforces.com/problemset/problem/1520/D) | [1520D.py](хэши/1520D.py) | [OK · 109 мс](https://codeforces.com/problemset/submission/1520/403295050) |
| [Remove Two Letters](https://codeforces.com/problemset/problem/1800/D) | [1800D.py](хэши/1800D.py) | [OK · 93 мс](https://codeforces.com/problemset/submission/1800/403295064) |
| [Watto and Mechanism](https://codeforces.com/problemset/problem/514/C) | [514C.py](хэши/514C.py) | Локальные тесты |

## Задачи с собеседований

Нумерация соответствует исходному документу. [Тесты](задачи%20с%20собесов/test_solutions.py) включают примеры и граничные случаи.

| № | Задача | Подход |
|---:|---|---|
| 1 | [LRU Cache](задачи%20с%20собесов/01_lru_cache.py) | OrderedDict |
| 2 | [Find Median from Data Stream](задачи%20с%20собесов/02_median_finder.py) | Две кучи |
| 3 | [Number of Islands](задачи%20с%20собесов/03_number_of_islands.py) | Итеративный DFS |
| 4 | [Word Ladder](задачи%20с%20собесов/04_word_ladder.py) | Двунаправленный BFS |
| 5 | [Course Schedule](задачи%20с%20собесов/05_course_schedule.py) | Топологическая сортировка |
| 6 | [Serialize and Deserialize Binary Tree](задачи%20с%20собесов/06_tree_codec.py) | Прямой обход со стеком |
| 7 | [Merge K Sorted Lists](задачи%20с%20собесов/07_merge_k_lists.py) | Куча голов списков |
| 8 | [Trapping Rain Water](задачи%20с%20собесов/08_trapping_rain_water.py) | Два указателя |
| 9 | [Word Break](задачи%20с%20собесов/09_word_break.py) | Динамическое программирование и префиксное дерево |
| 10 | [Search in Rotated Sorted Array](задачи%20с%20собесов/10_rotated_search.py) | Бинарный поиск |
| 11 | [Meeting Rooms II](задачи%20с%20собесов/11_meeting_rooms.py) | Куча времён окончания |
| 12 | [Product of Array Except Self](задачи%20с%20собесов/12_product_except_self.py) | Префиксные и суффиксные произведения |
| 13 | [Accounts Merge](задачи%20с%20собесов/13_accounts_merge.py) | Система непересекающихся множеств |
| 14 | [Combination Sum](задачи%20с%20собесов/14_combination_sum.py) | Поиск с возвратом |
| 15 | [Single Number II](задачи%20с%20собесов/15_single_number_ii.py) | Две битовые маски |
