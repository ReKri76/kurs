import random


def create_sorted_array(size, max_value) -> list:
    arr = [0.0] * size
    max_step = float(max_value / size)
    arr[0] = random.random() * max_step
    for i in range(1, size):
        arr[i] = arr[i - 1] + random.random() * max_step
    return arr

def create_unsorted_array(size, max_value) -> list:
    arr = [0.0] * size
    arr[0] = random.random() * max_value
    for i in range(1, size):
        arr[i] = arr[i - 1] + random.random() * max_value
    return arr

def create_reverse_sorted_array(size, max_value) -> list:
    arr = [0.0] * size
    max_step = float(max_value / size)
    arr[-1] = random.random() * max_step
    for i in range(size-1, 0, -1):
        arr[i] = arr[i + 1] + random.random() * max_step
    return arr

def create_partially_sorted_array(size, max_value) -> list:
    #хз что имеетя в виду
    return None