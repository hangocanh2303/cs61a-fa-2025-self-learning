# def buy(fruits_to_buy: list[str], prices: dict[str, int], total_amount: int) -> None:
#     """Print ways to buy some of each fruit so that the sum of prices is amount.
#
#     >>> prices = {'oranges': 4, 'apples': 3, 'bananas': 2, 'kiwis': 9}
#     >>> buy(['apples', 'oranges', 'bananas'], prices, 12)  # We can only buy apple, orange, and banana, but not kiwi
#     [2 apples][1 orange][1 banana]
#     >>> buy(['apples', 'oranges', 'bananas'], prices, 16)
#     [2 apples][1 orange][3 bananas]
#     [2 apples][2 oranges][1 banana]
#     >>> buy(['apples', 'kiwis'], prices, 36)
#     [3 apples][3 kiwis]
#     [6 apples][2 kiwis]
#     [9 apples][1 kiwi]
#     """
#     def add(fruits: list[str], amount: int, cart: str) -> None:
#         if fruits == [] and amount == 0:
#             print(cart)
#         elif fruits and amount > 0:
#             fruit = fruits[0]
#             price = prices[fruit]
#             for k in range(1, amount // price + 1): # maximum amount of that fruit
#                 # Hint: The display function will help you add fruit to the cart.
#                 add(fruits[1:], amount - (price * k) , cart + display(fruit, k))
#     add(fruits_to_buy, total_amount, '')
#
#
# def display(fruit: str, count: int) -> str:
#     """Display a count of a fruit in square brackets.
#
#     >>> display('apples', 3)
#     '[3 apples]'
#     >>> display('apples', 1)
#     '[1 apple]'
#     >>> print(display('apples', 3) + display('kiwis', 3))
#     [3 apples][3 kiwis]
#     """
#     assert count >= 1 and fruit[-1] == 's'
#     if count == 1:
#         fruit = fruit[:-1]  # get rid of the plural s
#     return '[' + str(count) + ' ' + fruit + ']'

# prices = {'oranges': 4, 'apples': 3, 'bananas': 2, 'kiwis': 9}
# buy(['apples', 'oranges', 'bananas'], prices, 12)

def tree(label, branches=[]):
    for branch in branches:
        assert is_tree(branch), 'branches must be trees'
    return [label] + list(branches)

def label(tree):
    return tree[0]

def branches(tree):
    return tree[1:]

def is_leaf(tree):
    return not branches(tree)

def is_tree(tree):
    if type(tree) != list or len(tree) < 1:
        return False
    for branch in branches(tree):
        if not is_tree(branch):
            return False
    return True

t2 = tree(5, [tree(6), tree(7)])
t1 = tree(3, [tree(4), t2])

result = label(min(branches(max([t1, t2], key=label)), key=label))
print(result)

def has_path(t, p):
    """Return whether tree t has a path from the root with labels p.

    >>> t2 = tree(5, [tree(6), tree(7)])
    >>> t1 = tree(3, [tree(4), t2])
    >>> has_path(t1, [5, 6])        # This path is not from the root of t1
    False
    >>> has_path(t2, [5, 6])        # This path is from the root of t2
    True
    >>> has_path(t1, [3, 5])        # This path does not go to a leaf, but that's ok
    True
    >>> has_path(t1, [3, 5, 6])     # This path goes to a leaf
    True
    >>> has_path(t1, [3, 4, 5, 6])  # There is no path with these labels
    False
    """
    if p == [label(t)]:  # when len(p) is 1
        return True
    elif label(t) != p[0]:
        return False
    else:
        "*** YOUR CODE HERE ***"
        for branch in branches(t):
            if has_path(branch, p[1:]):
                return True
        return False


def find_path(t, x):
    """
    >>> t2 = tree(5, [tree(6), tree(7)])
    >>> t1 = tree(3, [tree(4), t2])
    >>> find_path(t1, 5)
    [3, 5]
    >>> find_path(t1, 4)
    [3, 4]
    >>> find_path(t1, 6)
    [3, 5, 6]
    >>> find_path(t2, 6)
    [5, 6]
    >>> print(find_path(t1, 2))
    None
    """
    if label(t) == x:
        return [x]
    for branch in branches(t):
        path = find_path(branch, x)
        if path:
            return [label(t)] + path
    return None

def print_tree(t, indent=0):
    print('  ' * indent + str(label(t)))
    for b in branches(t):
        print_tree(b, indent + 1)

# print_tree(tree(5, [tree(2), tree(1, [tree(2)]), tree(1, [tree(1)])]))

def only_paths(t, n):
    """Return a tree with only the nodes of t along paths from the root to a leaf of t
    for which the node labels of the path sum to n. If no paths sum to n, return None.

    >>> print_tree(only_paths(tree(5, [tree(2), tree(1, [tree(2)]), tree(1, [tree(1)])]), 7))
    5
      2
      1
        1
    >>> t = tree(3, [tree(4), tree(1, [tree(3, [tree(2)]), tree(2, [tree(1)]), tree(5), tree(3)])])
    >>> print_tree(only_paths(t, 7))
    3
      4
      1
        2
          1
        3
    >>> print_tree(only_paths(t, 9))
    3
      1
        3
          2
        5
    >>> print(only_paths(t, 3))
    None
    """
    if label(t) == n and is_leaf(t):
        return t
    new_branches = [only_paths(b, n - label(t)) for b in branches(t)]
    # if len(new_branches):
    #     return tree(label(t), [b for b in new_branches if is_tree(b)])
    if any(new_branches):
        return tree(label(t), [b for b in new_branches if b])