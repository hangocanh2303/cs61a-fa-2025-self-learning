# def minimum_mewtations(typed: str, source: str, limit: int) -> int:
#     """A diff function for autocorrect that computes the edit distance from TYPED to SOURCE.
#     This function takes in a string TYPED, a string SOURCE, and a number LIMIT.
#
#     Arguments:
#         typed: a starting word
#         source: a string representing a desired goal word
#         limit: a number representing an upper bound on the number of edits
#
#     >>> big_limit = 10
#     >>> minimum_mewtations("cats", "scat", big_limit)       # cats -> scats -> scat
#     2
#     >>> minimum_mewtations("purng", "purring", big_limit)   # purng -> purrng -> purring
#     2
#     >>> minimum_mewtations("ckiteus", "kittens", big_limit) # ckiteus -> kiteus -> kitteus -> kittens
#     3
#     """
#     # assert False, 'Remove this line'
#     len_t = len(typed)
#     len_s = len(source)
#     if len_t == 0 or len_s == 0: # Base cases should go here, you may add more base cases as needed.
#         # BEGIN
#         "*** YOUR CODE HERE ***"
#         return len_t + len_s
#         # END
#     if limit < 0:
#         return 1000
#     # Recursive cases should go below here
#     if typed[0] == source[0]: # Feel free to remove or add additional cases
#         # BEGIN
#         "*** YOUR CODE HERE ***"
#         return minimum_mewtations(typed[1:], source[1:], limit)
#         # END
#     else:
#         add = 1 + minimum_mewtations(typed, source[1:], limit - 1)
#         remove = 1 + minimum_mewtations(typed[1:], source, limit - 1)
#         substitute = 1 + minimum_mewtations(typed[1:], source[1:], limit - 1)
#
#         # BEGIN
#         "*** YOUR CODE HERE ***"
#         return min(add, remove, substitute)
#         # END
#
# print(minimum_mewtations("speling", "spelling", 10))

from cats import report_progress, get_time, check_words_and_times

print_progress = lambda d: print('ID:', d['id'], 'Progress:', d['progress'])
typed = ['I', 'have', 'begun']
source = ['I', 'have', 'begun', 'to', 'type']
print_progress({'id': 1, 'progress': 0.6})

# def report_progress(typed: list[str], source: list[str], user_id: int, upload) -> float:
#     """Upload a report of your id and progress so far to the multiplayer server.
#     Returns the progress so far.
#
#     Arguments:
#         typed: a list of the words typed so far
#         source: a list of the words in the typing source
#         user_id: a number representing the id of the current user
#         upload: a function used to upload progress to the multiplayer server
#
#     >>> print_progress = lambda d: print('ID:', d['id'], 'Progress:', d['progress'])
#     >>> # The above function displays progress in the format ID: __, Progress: __
#     >>> print_progress({'id': 1, 'progress': 0.6})
#     ID: 1 Progress: 0.6
#     >>> typed = ['how', 'are', 'you']
#     >>> source = ['how', 'are', 'you', 'doing', 'today']
#     >>> report_progress(typed, source, 2, print_progress)
#     ID: 2 Progress: 0.6
#     0.6
#     >>> report_progress(['how', 'aree'], source, 3, print_progress)
#     ID: 3 Progress: 0.2
#     0.2
#     """
#     # BEGIN PROBLEM 8
#     "*** YOUR CODE HERE ***"
#     count = 0
#     for i in range(len(source)):
#             if typed[i] == source[i]:
#                 count += 1
#             else:
#                 break
#     progress = count / len(source)
#     dict_progress = {
#         'id': user_id,
#         'progress': progress,
#     }
#     upload(dict_progress)
#     return progress
#
# report_progress(typed, source, 1, print_progress)

# def time_per_word(words: list[str], timestamps_per_player: list[list[int]]) -> dict:
#     """Return a dictionary {'words': words, 'times': times} where times
#     is a list of lists that stores the durations it took each player to type
#     each word in words.
#
#     Arguments:
#         words: a list of words, in the order they are typed.
#         timestamps_per_player: A list of lists of timestamps including the time
#                           each player started typing, followed by the time each
#                           player finished typing each word.
#
#     >>> p = [[75, 81, 84, 90, 92], [19, 29, 35, 36, 38]]
#     >>> result = time_per_word(['collar', 'plush', 'blush', 'repute'], p)
#     >>> result['words']
#     ['collar', 'plush', 'blush', 'repute']
#     >>> result['times']
#     [[6, 3, 6, 2], [10, 6, 1, 2]]
#     """
#     tpp = timestamps_per_player  # A shorter name (for convenience)
#     # BEGIN PROBLEM 9
#     times = [[timestamps[i+1] - timestamps[i] for i in range(len(timestamps)) if (i + 1) < len(timestamps)] for timestamps in tpp]  # You may remove this line
#     # END PROBLEM 9
#     return {'words': words, 'times': times}
#
# p = [[75, 81, 84, 90, 92], [19, 29, 35, 36, 38]]
# result = time_per_word(['collar', 'plush', 'blush', 'repute'], p)
# print(result)

def fastest_words(words_and_times: dict) -> list[list[str]]:
    """Return a list of lists indicating which words each player typed fastest.
    In case of a tie, the player with the lower index is considered to be the one who typed it the fastest.

    Arguments:
        words_and_times: a dictionary {'words': words, 'times': times} where
        words is a list of the words typed and times is a list of lists of times
        spent by each player typing each word.

    >>> p0 = [5, 1, 3]
    >>> p1 = [4, 1, 6]
    >>> fastest_words({'words': ['Just', 'have', 'fun'], 'times': [p0, p1]})
    [['have', 'fun'], ['Just']]
    >>> p0  # input lists should not be mutated
    [5, 1, 3]
    >>> p1
    [4, 1, 6]
    """
    check_words_and_times(words_and_times)  # verify that the input is properly formed
    words, times = words_and_times['words'], words_and_times['times']
    player_indices = range(len(times))  # contains an *index* for each player
    word_indices = range(len(words))    # contains an *index* for each word
    # BEGIN PROBLEM 10
    "*** YOUR CODE HERE ***"
    result = [[] for _ in player_indices]
    for w in word_indices:
        min_time_for_word = get_time(times, player_indices[0], w)
        player_and_min_time = {'player': player_indices[0], 'min_time': min_time_for_word}
        for p in player_indices:
            current_time_for_word = get_time(times, p, w)
            if current_time_for_word < min_time_for_word:
                min_time_for_word = current_time_for_word
                player_and_min_time['player'] = p
                player_and_min_time['min_time'] = min_time_for_word
                # result[p] = result[p] + [words[w]]
        result[player_and_min_time['player']] = result[player_and_min_time['player']] + [words[w]]
    return result
    # END PROBLEM 10

p0 = [2, 2, 3]
p1 = [6, 1, 2]
get_time([p0, p1], 0, 1)
fastest_words({'words': ['What', 'great', 'luck'], 'times': [p0, p1]})