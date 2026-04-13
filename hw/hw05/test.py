def stair_ways(n):
    """
    Yield all the ways to climb a set of n stairs taking
    1 or 2 steps at a time.

    >>> list(stair_ways(0))
    [[]]
    >>> s_w = stair_ways(4)
    >>> sorted([next(s_w) for _ in range(5)])
    [[1, 1, 1, 1], [1, 1, 2], [1, 2, 1], [2, 1, 1], [2, 2]]
    >>> list(s_w) # Ensure you're not yielding extra
    []
    """
    "*** YOUR CODE HERE ***"
    if n == 0:
        yield []
    if n > 0:
        for stair in stair_ways(n-1):
            yield stair + [1]
        for stair in stair_ways(n-2):
            yield stair + [2]
    #
    # if n == 0:
    #     yield []
    # if n > 0:
    #     yield from (ways + [1] for ways in stair_ways(n - 1))
    #     yield from (ways + [2] for ways in stair_ways(n - 2))