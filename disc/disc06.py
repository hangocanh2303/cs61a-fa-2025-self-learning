# from typing import Iterator
#
#
# def count_occurrences(t: Iterator[int], n: int, x: int) -> int:
#     """Return the number of times that x is equal to one of the
#     first n elements of iterator t.
#
#     >>> s = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
#     >>> count_occurrences(s, 10, 9)
#     3
#     >>> t = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
#     >>> count_occurrences(t, 3, 10)
#     2
#     >>> u = iter([3, 2, 2, 2, 1, 2, 1, 4, 4, 5, 5, 5])
#     >>> count_occurrences(u, 1, 3)  # Only iterate over 3
#     1
#     >>> count_occurrences(u, 3, 2)  # Only iterate over 2, 2, 2
#     3
#     >>> list(u)                     # Ensure that the iterator has advanced the right amount
#     [1, 2, 1, 4, 4, 5, 5, 5]
#     >>> v = iter([4, 1, 6, 6, 7, 7, 6, 6, 2, 2, 2, 5])
#     >>> count_occurrences(v, 6, 6)
#     2
#     """
#     "*** YOUR CODE HERE ***"
#     i, count = 0, 0
#     for e in t:
#         if i < n:
#             if e == x:
#                 count += 1
#         i += 1
#     return count
#
# s = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
#
# print(count_occurrences(s, 10, 9))
# from typing import Iterator
#
#
# def repeated(t: Iterator[int], k: int) -> int:
#     """Return the first value in iterator t that appears k times in a row,
#     calling next on t as few times as possible.
#
#     >>> s = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
#     >>> repeated(s, 2)
#     9
#     >>> t = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
#     >>> repeated(t, 3)
#     8
#     >>> u = iter([3, 2, 2, 2, 1, 2, 1, 4, 4, 5, 5, 5])
#     >>> repeated(u, 3)
#     2
#     >>> repeated(u, 3)
#     5
#     >>> v = iter([4, 1, 6, 6, 7, 7, 8, 8, 2, 2, 2, 5])
#     >>> repeated(v, 3)
#     2
#     """
#     assert k > 1
#     "*** YOUR CODE HERE ***"
#     # is_repeated = True
#     # current = 0
#     # for i in range(k):
#     #     current = next(t)
#     #     next_val = next(t)
#     #     if current != next_val:
#     #         is_repeated = False
#     #         break
#     # if is_repeated:
#     #     return current
#     # cur_val = 0
#     # next_val = 0
#     # for i in range(k):
#     #     cur_val = next(t)
#     #     next_val = next(t)
#     #     if cur_val != next_val:
#     #
#     #         break
#     conti = next(t)
#     count = 1
#     while (count < k):
#         next_val = next(t)
#         if (next_val == conti):
#             count += 1
#         else:
#             conti = next_val
#             count = 1
#     return conti
#
#
#
# s = iter([10, 9, 10, 9, 9, 10, 8, 8, 8, 7])
#
# repeated(s, 2)

# def gen_fib():
#     n, add = 0, 1
#     while True:
#         yield n
#         n, add = n + add, n
#
# print(next(filter(lambda n: n > 2025, gen_fib())))

def differences(t):
    """Yield the differences between adjacent values from iterator t.

    >>> list(differences(iter([5, 2, -100, 103])))
    [-3, -102, 203]
    >>> next(differences(iter([39, 100])))
    61
    """
    "*** YOUR CODE HERE ***"
    # curr_val = next(t)
    # next_val = next(t)
    # try:
    #     while(True):
    #         yield next_val - curr_val
    #         curr_val = next_val
    #         next_val = next(t)
    # except StopIteration:
    #     pass
    curr_val = next(t)
    for val in t:
        yield val - curr_val
        curr_val = val

def partition_gen(n, m):
    """Yield the partitions of n using parts up to size m.

    >>> for partition in sorted(partition_gen(6, 4)):
    ...     print(partition)
    1 + 1 + 1 + 1 + 1 + 1
    1 + 1 + 1 + 1 + 2
    1 + 1 + 1 + 3
    1 + 1 + 2 + 2
    1 + 1 + 4
    1 + 2 + 3
    2 + 2 + 2
    2 + 4
    3 + 3
    """
    assert n > 0 and m > 0
    if n == m:
        yield str(n)
    if n - m > 0:
        "*** YOUR CODE HERE ***"
        for p in partition_gen(n - m, m):
            yield  p + " + " + str(m)
    if m > 1:
        "*** YOUR CODE HERE ***"
        yield from partition_gen(n, m - 1)

def squares(total, k):
    """Yield the ways in which perfect squares greater or equal to k*k sum to total.

    >>> list(squares(10, 1))  # All lists of perfect squares that sum to 10
    [[1, 1, 1, 1, 1, 1, 1, 1, 1, 1], [4, 1, 1, 1, 1, 1, 1], [4, 4, 1, 1], [9, 1]]
    >>> list(squares(20, 2))  # Only use perfect squares greater or equal to 4 (2*2).
    [[4, 4, 4, 4, 4], [16, 4]]
    """
    assert total > 0 and k > 0
    if total == k * k:
        yield [k * k]
    elif total > k * k:
        for s in squares(total - k * k, k):
            yield s + [k * k]
        yield from squares(total, k + 1)


