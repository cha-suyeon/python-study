def sum_func(num_list):
    sum_score = 0
    for num in num_list:
        sum_score += num
    return sum_score


def max_func(num_list):
    max_score = 0
    for num in num_list:
        if num > max_score:
            max_score = num

    return max_score


def min_func(num_list):
    min_score = float('inf')
    for num in num_list:
        if num < min_score:
            min_score = num

    return min_score
