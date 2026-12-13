class Node:
    def __init__(self, data, prev=None, next=None):
        self.data = data
        self.prev = prev
        self.next = next

class DoublyLinkedList:

    def __init__(self):
        self.head = None

    def addFirst(self, data):
        node = Node(data)
        if self.head is None:
            self.head = node
        else:
            self.head.prev = node
            node.next = self.head
            self.head = node

    def traverse(self):
        current = self.head
        while current:
            prev_id = id(current.prev) if current.prev is not None else None
            next_id = id(current.next) if current.next is not None else None
            print(f"prev = {prev_id} | data = {current.data} , id = {id(current)} | next={next_id}")
            current = current.next


li = DoublyLinkedList()
li.addFirst("C")
li.addFirst("B")
li.addFirst("A")
li.traverse()
