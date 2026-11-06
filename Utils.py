import random
import time
import math

from LinkedList import LinkedList

max_value = random.randint(2**10, 2**31-1)

def create_sorted_array(size) -> LinkedList:
    arr = LinkedList()
    max_step = float(max_value / size)
    arr.append(random.random() * max_step)
    last = arr.tail
    for i in range(1, size):
        arr.append(last.value + random.random() * max_step)
        last = last.next
    return arr

def create_unsorted_array(size) -> LinkedList:
    arr = LinkedList()
    for i in range(0, size):
        arr.append(random.random() * max_value)
    return arr

def create_reverse_sorted_array(size) -> LinkedList:
    arr = LinkedList()
    max_step = float(max_value / size)
    arr.append(max_value)
    last = arr.head
    for i in range(1, size):
        arr.append(last.value - random.random() * max_step)
        last = last.next
    return arr

def create_partially_sorted_array(size, percent) -> LinkedList:
    size_of_sorted_part = int(size * percent/100)
    size_of_unsorted_part = size - size_of_sorted_part
    arr = create_sorted_array(size_of_sorted_part)
    for i in range(size_of_unsorted_part):
        arr.append(random.random() * max_value)
    return arr

def knutt_sort(arr: LinkedList) -> float:
    time_start_sort = time.perf_counter()

    n = len(arr)
    h = 1
    while h < n:
        h = 3 * h + 1

    h = (h - 1) // 3

    while h > 0:
        for i in range(h, n):
            value = arr[i]
            j = i

            while j >= h and arr[j - h] > value:
                arr[j] = arr[j - h]
                j -= h

            arr[j] = value

        h = (h - 1) // 3

    time_end_sort = time.perf_counter()
    return time_end_sort - time_start_sort

def wirt_sort(arr: LinkedList) -> float:
    time_start_sort = time.perf_counter()
    n = len(arr)

    t = max(1, int(math.log2(n) - 1)) if n > 1 else 0
    gaps = [1]

    while len(gaps) < t:
        gaps.append(2 * gaps[-1] + 1)

    for h in reversed(gaps):
        for i in range(h, n):
            value = arr[i]
            j = i

            while j >= h and arr[j - h] > value:
                arr[j] = arr[j - h]
                j -= h

            arr[j] = value

    time_end_sort = time.perf_counter()
    return time_end_sort - time_start_sort


def double_sort(arr: LinkedList) -> float:
    time_start_sort = time.perf_counter()

    n = len(arr)
    h = n // 2

    while h > 0:
        for i in range(h, n):
            value = arr[i]
            j = i

            while j >= h and arr[j - h] > value:
                arr[j] = arr[j - h]
                j -= h

            arr[j] = value

        h //= 2

    time_end_sort = time.perf_counter()
    return time_end_sort - time_start_sort
