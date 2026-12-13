from utils import is_number


class Node:

    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def add_first(self, data):
        node = Node(data)
        node.next = self.head
        self.head = node

    def delete_first(self):
        if not self.head:
            raise ValueError("list is empty")
        self.head = self.head.next

    def add_last(self, data):
        node = Node(data)
        current_node = self.head

        if not current_node:
            self.head = node
        else:
            while current_node:
                if not current_node.next:
                    current_node.next = node
                    break
                current_node = current_node.next

    def delete_last(self):
        current_node = self.head
        # LinkedList is empty
        if not current_node:
            print("Linked List is empty")
            return

        # LinkedList has only one Node
        if not current_node.next:
            self.head = None
            return

        while current_node:
            next_node = current_node.next
            if not next_node.next:
                current_node.next = None
                return
            current_node = current_node.next

    def delete_value(self, value):

        if not self.head:
            return False

        if value == self.head.data:
            self.head = self.head.next
            return True

        current_node = self.head

        while current_node.next:
            if value == current_node.next.data:
                current_node.next = current_node.next.next
                return True

            current_node = current_node.next

        return False

    def search_by_value(self, value):
        current_node = self.head

        if not current_node:
            print("List is empty")
            return None

        while current_node:
            if current_node.data == value:
                return current_node
            current_node = current_node.next

        return None

    def length(self):
        count = 0
        current_node = self.head
        while current_node:
            count += 1
            current_node = current_node.next
        return count

    def is_empty(self):
        return False if self.head else True

    def traverse(self):
        current_node = self.head

        while current_node:
            print(f"data = {current_node.data}, next = {current_node.next}")
            current_node = current_node.next

    def insert_at(self, index, data):

        node = Node(data)

        length = self.length()

        if index > length or index < 0:
            raise IndexError("index out of range")
        elif index == 0:

            if not self.head:
                self.head = node
            else:
                node.next = self.head
                self.head = node
        else:
            i = 0
            current_node = self.head
            while current_node:
                if i == (index - 1):
                    node.next = current_node.next
                    current_node.next = node
                    break
                current_node = current_node.next
                i = i + 1

    def delete_at(self, index):

        if index < 0 or not self.head or index >= self.length():
            raise IndexError("index out of range")
        elif index == 0:
            self.head = self.head.next
        else:
            i = 0
            current_node = self.head
            while current_node:
                if i == (index - 1):
                    current_node.next = current_node.next.next
                    break
                i = i + 1
                current_node = current_node.next

    def clear(self):
        self.head = None

    def to_list(self):
        items = []
        current_node = self.head
        while current_node:
            items.append(current_node.data)
            current_node = current_node.next
        return items

    def update(self, index, data):

        if index < 0:
            raise IndexError("index out of range")

        i = 0
        current_node = self.head
        while current_node:
            if i == index:
                current_node.data = data
                return
            i = i + 1
            current_node = current_node.next

        raise IndexError("index out of range")

    def has_cycle_floyd(self):
        # Floyd's Cycle Detection
        # Slow Fast Pointer Approach
        slow = self.head
        fast = self.head

        while fast and fast.next:
            for _ in range(2):
                fast = fast.next
                if fast is slow:
                    return True
            slow = slow.next

        return False

    def has_cycle_set(self):
        # visited-set approach
        current_node = self.head
        seen = set()
        while current_node:
            if current_node in seen:
                return True
            seen.add(current_node)
            current_node = current_node.next
        return False

    def find_min(self):

        if self.head is None:
            raise ValueError("empty list")

        current_node = self.head
        min_value = current_node.data
        is_data_number = is_number(min_value)
        min_value_type = type(current_node.data)

        while current_node:

            if is_data_number and not is_number(current_node.data):
                raise TypeError("type mis-match")
            elif min_value_type != type(current_node.data):
                raise TypeError("type mis-match")

            if current_node.data < min_value:
                min_value = current_node.data
            current_node = current_node.next

        return min_value

    def reverse(self):

        current = self.head
        rev_list = LinkedList()

        while current:
            rev_list.add_first(current.data)
            current = current.next

        return rev_list

    def in_place_reverse(self):

        prev = None
        current = self.head

        while current:
            next = current.next
            current.next = prev
            prev = current
            current = next

        self.head = prev

    def get_middle(self):

        if self.head is None:
            raise ValueError("list is empty")

        fast = self.head
        slow = self.head

        while fast:
            fast = fast.next
            if not fast:
                break
            fast = fast.next
            slow = slow.next

        return slow

    def add_middle(self, data):

        node = Node(data)

        if self.head is None:
            self.head = node
            return

        slow = self.head
        fast = self.head

        while fast and fast.next:
            fast = fast.next
            fast = fast.next

            if fast:
                slow = slow.next

        node.next = slow.next
        slow.next = node

    def get_nth_from_end(self, n):

        if self.head is None:
            raise ValueError("list is empty")

        slow = self.head
        fast = self.head
        fast_step = 0
        slow_step = 0
        while fast:
            for _ in range(n):
                fast = fast.next
                fast_step = fast_step + 1
                if fast is None:
                    break

            if fast_step < n:
                raise ValueError("index out of range")
            
            for _ in range(fast_step-slow_step):
                slow = slow.next
                slow_step = slow_step + 1

            

        return slow