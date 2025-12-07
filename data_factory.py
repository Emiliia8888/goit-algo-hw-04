import random


def random_data(n):
    return [random.random() for _ in range(n)]


def sorted_data(n):
    return sorted(random_data(n))


def reversed_data(n):
    return sorted(random_data(n), reverse=True)


def nearly_sorted_data(n):
    a = sorted_data(n)
    # Swap 1% of elements
    for _ in range(n // 100):
        i, j = random.randrange(n), random.randrange(n)
        a[i], a[j] = a[j], a[i]
    return a
