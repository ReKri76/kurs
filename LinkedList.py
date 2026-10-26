class LinkedList:
    def __init__(self, items : list|None = None):
        self.head = None
        self.size = 0
        self.tail = None
        if items is not None:
            for item in items:
                node = Node(item)
                if self.tail is None:
                    self.head = node
                else:
                    self.tail.next = node
                self.tail = node
                self.size += 1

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

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

