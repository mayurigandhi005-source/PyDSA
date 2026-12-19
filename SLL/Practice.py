
class Node:
    def __init__(self, value):
        self.data = value
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    # 1. Create Linked List
    def create(self, new_node):
        if self.head == None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = new_node

    # 2. Insert at Beginning
    def insert_begin(self, new_node):
        new_node.next = self.head
        self.head = new_node

    # 3. Insert at Middle
    def insert_middle(self, new_node):
        temp = self.head

        temp = temp.next

        new_node.next = temp.next
        temp.next = new_node

    # 4. Insert at End
    def insert_end(self, new_node):
        if self.head == None:
            self.head = new_node
        else:
            temp = self.head

            while temp.next:
                temp = temp.next

            temp.next = new_node

    # 5. Delete a Node
    def delete(self, value):
        temp = self.head
        prev = None

        if temp == None:
            print("List is empty")
            return

        if temp.data == value:
            self.head = temp.next
            return

        while temp and temp.data != value:
            prev = temp
            temp = temp.next

        if temp == None:
            print("Value not present")
            return

        prev.next = temp.next

    # 6. Print Linked List
    def print(self):
        temp = self.head

        print("List elements:", end=" ")

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# Main Program
list1 = LinkedList()

list1.create(Node(10))
list1.create(Node(20))
list1.create(Node(30))

list1.insert_begin(Node(5))
list1.insert_middle(Node(25))
list1.insert_end(Node(40))

list1.delete(20)

list1.print()
