import random
import time
import math

from LinkedList import LinkedList


def create_sorted_array(size, max_value) -> LinkedList:
    arr = LinkedList()
    max_step = float(max_value / size)
    arr.append(random.random() * max_step)
    last = arr.head
    for i in range(1, size):
        arr.append(last.value + random.random() * max_step)
        last = last.next
    return arr

def create_unsorted_array(size, max_value) -> LinkedList:
    arr = LinkedList()
    for i in range(0, size):
        arr.append(random.random() * max_value)
    return arr

def create_reverse_sorted_array(size, max_value) -> LinkedList:
    arr = LinkedList()
    max_step = float(max_value / size)
    arr.append(max_value)
    last = arr.head
    for i in range(1, size):
        arr.append(last.value - random.random() * max_step)
        last = last.next
    return arr

def create_partially_sorted_array(size, max_value) -> LinkedList:
    #хз что имеетя в виду
    return None

def knutt_sort(ll: LinkedList) -> float:
    time_start_sort = time.perf_counter()

    arr = ll.to_array()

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

    sorted_ll = LinkedList(arr)
    ll.head = sorted_ll.head
    ll.size = sorted_ll.size

    time_end_sort = time.perf_counter()
    return time_end_sort - time_start_sort

def wirt_sort(ll: LinkedList) -> float:
    time_start_sort = time.perf_counter()

    arr = ll.to_array()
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

    sorted_ll = LinkedList(arr)
    ll.head = sorted_ll.head
    ll.size = sorted_ll.size

    time_end_sort = time.perf_counter()
    return time_end_sort - time_start_sort


def double_sort(ll: LinkedList) -> float:
    time_start_sort = time.perf_counter()

    arr = ll.to_array()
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

    sorted_ll = LinkedList(arr)
    ll.head = sorted_ll.head
    ll.size = sorted_ll.size

    time_end_sort = time.perf_counter()
    return time_end_sort - time_start_sort