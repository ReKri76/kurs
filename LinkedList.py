class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

class LinkedList:
    def __init__(self, value = None):
        self.tail = None
        if value is not None:
            self.head = Node(value)
            self.size = 1
            self.head.next = self.tail
        else:
            self.head = None
            self.size = 0

    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
            self.tail = node
            self.head.next = self.tail
        else:
            self.tail.next = node
            self.tail = self.tail.next
        self.size += 1

    def __normalize_index(self, index):
        if not isinstance(index, int):
            raise TypeError("LinkedList indices must be integers")
        if index < 0:
            index += self.size
        if index < 0 or index >= self.size:
            raise IndexError("LinkedList index out of range")
        return index

    def __get_node(self, index) -> Node:
        index = self.__normalize_index(index)
        cur = self.head
        for _ in range(index):
            cur = cur.next
        return cur

    def __getitem__(self, index):
        return self.__get_node(index).value

    def __setitem__(self, index, value):
        self.__get_node(index).value = value

    def to_array(self):
        cur = self.head
        result = [cur.value] * self.size
        for i in range(0, self.size):
            if cur:
                result[i] = cur.value
                cur = cur.next
        return result

    def copy(self):
        res = LinkedList()
        cur = self.head
        while cur:
            res.append(cur.value)
            cur = cur.next
        return res

    def __len__(self):
        return self.size
