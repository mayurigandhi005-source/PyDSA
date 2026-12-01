# Stack using linked list (Railway Ticket Booking)
class Node:
    def __init__(self, ticket_id):
        self.data = ticket_id
        self.next = None


class stack:
    def __init__(self):
        self.top = None

    def isempty(self):
        return self.top is None

    def push(self, new_node):
        new_node.next = self.top
        self.top = new_node
        print("Booked ticket:", new_node.data)

    def pop(self):
        if self.isempty():
            print("Stack is empty. No ticket to cancel.")
        else:
            temp = self.top
            print("Cancelled ticket ID:", temp.data)
            self.top = self.top.next
            temp = None

    def search(self, ticket_id):
        if self.isempty():
            print("Stack is empty")
            return
        temp = self.top
        found = False
        while temp:
            if temp.data == ticket_id:
                print("Ticket found:", temp.data)
                found = True
                break
            temp = temp.next
        if not found:
            print("Ticket not found:", ticket_id)

    def count_tickets(self):
        temp = self.top
        count = 0
        while temp:
            count += 1
            temp = temp.next
        print("Total booked tickets:", count)

    def print(self):
        if self.isempty():
            print("Stack is empty")
        else:
            temp = self.top
            print("Booked tickets (latest first)...")
            while temp:
                print(temp.data)
                temp = temp.next


st = stack()
st.push(Node(101))
st.push(Node(102))
st.push(Node(103))
st.push(Node(104))
st.print()
st.count_tickets()
st.search(102)
st.pop()
st.print()
st.count_tickets()