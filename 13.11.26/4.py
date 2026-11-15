class Node:
    def __init__ (self, value = None):
        self.value = value
        self.prev = None
        self.next = None

class betterLinkedList:
    def __init__(self):
        self.head = None
        self.end = None
        self.size = 0

    def len(self):
        return self.size

    def paste(self, index, value):
        node = Node(value)

        if self.size == 0:
            self.head = node
            self.end = node

        elif index == 0:
            node.next = self.head
            self.head.prev = node
            self.head = node

        elif index == self.size:
            self.end.next = node
            node.prev = self.end
            self.end = node

        else:
            x = self.head
            for _ in range(index):
                x = x.next

            node.prev = x.prev
            node.next = x
            x.prev.next = node
            x.prev = node

        self.size += 1

    def delete(self, index):
        if self.size == 0:
            return "Impossible to delete. List is empty."

        elif self.size == 1:
            self.head = None
            self.end = None
        
        elif index == 0:
            self.head = self.head.next
            self.head.prev = None
        
        elif index == self.size - 1:
            self.end = self.end.prev
            self.end.next = None
        
        else:
            x = self.head
            for _ in range(index):
                x = x.next
        
            x.prev.next = x.next
            x.next.prev = x.prev
        
        self.size -= 1

    def get_value(self, index):
        if self.size == 0:
            print("Error. Empty list.")
            return
        
        else:
            x = self.head
            for _ in range(index):
                x = x.next

            return x.value

    def print_list(self):
        if self.size > 0:
            x = self.head
            print(x.value, end=" ")
            for _ in range(self.size - 1):
                x = x.next
                print(x.value, end=" ")
            print("")
            return
        else:
            return 0
