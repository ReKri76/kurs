import random
import time
import math

from LinkedList import LinkedList


def create_sorted_array(size, max_value) -> LinkedList:
    arr = LinkedList()
    max_step = float(max_value / size)
    arr.append(random.random() * max_step)
    last = arr.tail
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
    #Список будет представлять собой несколько последовательностей, каждая из которых будет отсортирована по возрастанию,
    #но в целом порядок элементов всей последовательности не обязательно будет отсортирован
    # [1,2,5,3,4,8,7,10,13], например
    arr = LinkedList()
    size_of_part = random.randint(2, size//2)
    count_of_part = size // size_of_part
    for i in range(0, count_of_part):
        max_step = float(max_value / size_of_part)
        arr.append(random.random() * max_step)
        last = arr.tail
        for i in range(1, size_of_part):
            arr.append(last.value + random.random() * max_step)
            last = last.next
    return arr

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
    ll.size = sorted_ll.size

    time_end_sort = time.perf_counter()
    return time_end_sort - time_start_sort