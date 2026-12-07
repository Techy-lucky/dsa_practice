class Node:
    def __init__(self, ticket_id):
        self.ticket_id = ticket_id
        self.next = None


class TicketStack:
    def __init__(self):
        self.head = None  # Points to the top (most recently booked) ticket

    def is_empty(self):
        return self.head is None

    # 1. Push a ticket ID whenever a ticket is booked
    def push(self, ticket_id):
        new_node = Node(ticket_id)
        new_node.next = self.head
        self.head = new_node
        print(f"Ticket booked: {ticket_id}")

    # 2. Display all booked ticket IDs (latest first)
    def display(self):
        if self.is_empty():
            print("No booked tickets.")
            return
        curr = self.head
        print("Booked tickets (latest first):", end=" ")
        while curr is not None:
            print(curr.ticket_id, end=" -> ")
            curr = curr.next
        print("None")

    # 3 & 4. Cancel the most recently booked ticket and display the cancelled ID
    def pop(self):
        if self.is_empty():
            print("No tickets to cancel.")
            return None
        cancelled_id = self.head.ticket_id
        self.head = self.head.next
        print(f"Cancelled ticket ID: {cancelled_id}")
        return cancelled_id

    # 5. Search for a particular ticket ID
    def search(self, target_id):
        curr = self.head
        while curr is not None:
            if curr.ticket_id == target_id:
                print(f"Ticket {target_id} found.")
                return True
            curr = curr.next
        print(f"Ticket {target_id} not found.")
        return False

    # 6. Display the total number of booked tickets
    def count(self):
        total = 0
        curr = self.head
        while curr is not None:
            total += 1
            curr = curr.next
        print(f"Total booked tickets: {total}")
        return total


# --- Driver Code (Test) ---
if __name__ == "__main__":
    tickets = TicketStack()

    tickets.push("T101")
    tickets.push("T102")
    tickets.push("T103")

    tickets.display()
    tickets.count()
    tickets.search("T102")

    tickets.pop()       # Cancels T103 (latest booking)
    tickets.display()
    tickets.count()