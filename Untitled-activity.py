class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = new_node

    def insert_at(self, data, position):
        new_node = Node(data)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
            return True

        current = self.head
        count = 0
        while current and count < position - 1:
            current = current.next
            count += 1

        if not current:
            return False  # position out of bounds

        new_node.next = current.next
        current.next = new_node
        return True

    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" -> " if current.next else "\n")
            current = current.next

    def search(self, key):
        current = self.head
        while current:
            if current.data == key:
                return True
            current = current.next
        return False

    def update(self, old_data, new_data):
        current = self.head
        while current:
            if current.data == old_data:
                current.data = new_data
                return True
            current = current.next
        return False

    def delete(self, key):
        current = self.head
        prev = None

        while current:
            if current.data == key:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                return True
            prev = current
            current = current.next
        return False

# Interactive Example
if __name__ == "__main__":
    ll = LinkedList()

    while True:
        print("\nMenu: 1.Append 2.Insert At Position 3.Print 4.Search 5.Update 6.Delete 7.Exit")
        choice = input("Enter choice: ")

        if choice == '1':
            data = input("Enter data to append: ")
            ll.append(data)

        elif choice == '2':
            data = input("Enter data to insert: ")
            pos = int(input("Enter position (0-based): "))
            if not ll.insert_at(data, pos):
                print("Position out of bounds.")

        elif choice == '3':
            ll.print_list()

        elif choice == '4':
            key = input("Enter data to search: ")
            found = ll.search(key)
            print("Found!" if found else "Not Found!")

        elif choice == '5':
            old_data = input("Enter data to update: ")
            new_data = input("Enter new data: ")
            if ll.update(old_data, new_data):
                print("Updated successfully.")
            else:
                print("Data not found.")

        elif choice == '6':
            key = input("Enter data to delete: ")
            if ll.delete(key):
                print("Deleted successfully.")
            else:
                print("Data not found.")

        elif choice == '7':
            print("Exiting...")
            break

        else:
            print("Invalid choice. Try again.")
