
class Node:
    def __init__(self, value):
        self.data = value
        self.prev = None
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # 1. Create / Insert at End
    def create(self, new_node):
        if self.head == None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = new_node
            new_node.prev = temp

    # 2. Insert at Beginning
    def insert_begin(self, new_node):
        new_node.next = self.head

        if self.head:
            self.head.prev = new_node

        self.head = new_node

    # 3. Insert at End
    def insert_end(self, new_node):
        if self.head == None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = new_node
            new_node.prev = temp

    # 4. Insert at Specific Position (1-based)
    def insert_middle(self, new_node, pos):
        if pos == 1:
            self.insert_begin(new_node)
            return

        temp = self.head
        count = 1

        while temp and count < pos - 1:
            temp = temp.next
            count += 1

        if temp == None:
            print("Invalid position")
            return

        new_node.next = temp.next
        new_node.prev = temp

        if temp.next:
            temp.next.prev = new_node

        temp.next = new_node

    # 5. Delete from Beginning
    def delete_begin(self):
        if self.head == None:
            print("List is empty")
            return

        self.head = self.head.next

        if self.head:
            self.head.prev = None

    # 6. Delete from End
    def delete_end(self):
        if self.head == None:
            print("List is empty")
            return

        temp = self.head

        if temp.next == None:
            self.head = None
            return

        while temp.next:
            temp = temp.next

        temp.prev.next = None

    # 7. Delete by Value
    def delete(self, value):
        temp = self.head

        while temp and temp.data != value:
            temp = temp.next

        if temp == None:
            print("Value not found")
            return

        if temp.prev:
            temp.prev.next = temp.next
        else:
            self.head = temp.next

        if temp.next:
            temp.next.prev = temp.prev

    # 8. Search
    def search(self, value):
        temp = self.head

        while temp:
            if temp.data == value:
                print("Value found:", value)
                return

            temp = temp.next

        print("Value not found")

    # 9. Display Forward
    def display(self):
        temp = self.head

        if temp == None:
            print("List is empty")
            return

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next

        print("None")

    # 10. Display Backward
    def display_backward(self):
        temp = self.head

        if temp == None:
            print("List is empty")
            return

        while temp.next:
            temp = temp.next

        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.prev

        print("None")

    # 11. Count Nodes
    def count(self):
        temp = self.head
        total = 0

        while temp:
            total += 1
            temp = temp.next

        print("Total nodes:", total)


# Main Program
l = LinkedList()

l.create(Node(10))
l.create(Node(20))
l.create(Node(30))

print("Original List:")
l.display()

print("\nInsert at Beginning:")
l.insert_begin(Node(5))
l.display()

print("\nInsert at End:")
l.insert_end(Node(40))
l.display()

print("\nInsert at Position 3:")
l.insert_middle(Node(15), 3)
l.display()

print("\nDelete from Beginning:")
l.delete_begin()
l.display()

print("\nDelete from End:")
l.delete_end()
l.display()

print("\nDelete value 20:")
l.delete(20)
l.display()

print("\nSearch value 30:")
l.search(30)

print("\nForward Display:")
l.display()

print("\nBackward Display:")
l.display_backward()

print("\nCount:")
l.count()
