class LinkedList:
    def __init__(self, items : list|None = None):
        self.head = None
        self.size = 0
        if items is not None:
            tail = None
            for item in items:
                node = Node(item)
                if tail is None:
                    self.head = node
                else:
                    tail.next = node
                tail = node
                self.size += 1

    def append(self, value):
        node = Node(value)
        if self.head is None:
            self.head = node
        else:
            cur = self.head
            while cur.next:
                cur = cur.next
            cur.next = node
        self.size += 1

    def to_array(self):
        cur = self.head
        result = [cur.value] * self.size
        while cur:
            result.append(cur.value)
            cur = cur.next
        return result

    def __len__(self):
        return self.size

class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

