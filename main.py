"""GROUP 1: PRINTING SHOP - A ready-made OOP program for code understanding.
Two classes only. Data is stored in orders.txt in the same folder.
"""


class PrintOrder:
    """One PrintOrder object represents ONE printing job."""

    def __init__(self, order_id, student_name, printing_type, pages, status="Pending"):
        self.order_id = order_id
        self.student_name = student_name
        self.printing_type = printing_type  # "BW" or "COLOR"
        self.pages = pages
        self.status = status

    def calculate_total(self):
        # Black-and-white costs 2 THB/page; colour costs 5 THB/page.
        if self.printing_type == "BW":
            price_per_page = 2
        else:
            price_per_page = 5
        return self.pages * price_per_page

    def display(self):
        print(f"{self.order_id} | {self.student_name} | {self.printing_type} | "
              f"{self.pages} pages | {self.calculate_total()} THB | {self.status}")

    def complete_order(self):
        # An already completed order must not be completed again.
        if self.status == "Completed":
            print("This order is already completed.")
            return False
        self.status = "Completed"
        return True


class PrintingShop:
    """Manages a LIST of PrintOrder objects and the text file."""

    def __init__(self):
        self.orders = []
        self.load_orders()  # When the app starts, restore previous objects.

    def load_orders(self):
        try:
            with open("orders.txt", "r", encoding="utf-8") as file:
                for line in file:
                    parts = line.strip().split("|")
                    if len(parts) == 5 and parts[3].isdigit():
                        # Restore all attributes, including the saved status.
                        order = PrintOrder(parts[0], parts[1], parts[2],
                                           int(parts[3]), parts[4])
                        self.orders.append(order)
        except FileNotFoundError:
            # It is okay if the file does not exist on the first run.
            pass

    def save_orders(self):
        # Writing the entire list keeps edited statuses up to date.
        with open("orders.txt", "w", encoding="utf-8") as file:
            for order in self.orders:
                file.write(f"{order.order_id}|{order.student_name}|"
                           f"{order.printing_type}|{order.pages}|{order.status}\n")

    def ask_name(self, prompt):
        while True:
            name = input(prompt).strip()
            if name and "|" not in name:
                return name
            print("Enter a name without the | symbol.")

    def ask_pages(self):
        while True:
            try:
                pages = int(input("Number of pages: "))
                if pages > 0:
                    return pages
            except ValueError:
                pass
            print("Please enter a whole number greater than 0.")

    def find_order(self, order_id):
        for order in self.orders:
            if order.order_id.upper() == order_id.upper():
                return order
        return None

    def add_order(self):
        name = self.ask_name("Student name: ")
        while True:
            choice = input("Printing type (1 = BW, 2 = COLOR): ").strip()
            if choice in ("1", "2"):
                break
            print("Please select 1 or 2.")
        printing_type = "BW" if choice == "1" else "COLOR"
        pages = self.ask_pages()
        # No deletion feature exists, so a list-length ID is suitable here.
        new_id = f"O{len(self.orders) + 1:03d}"
        order = PrintOrder(new_id, name, printing_type, pages)
        self.orders.append(order)  # The Library-like manager stores an object.
        self.save_orders()
        print(f"Added {new_id}; total = {order.calculate_total()} THB (Pending).")
        print(f"Order {new_id} has been successfully saved.")

    def view_orders(self):
        if not self.orders:
            print("No orders found.")
        for order in self.orders:
            order.display()
        print(f"Total orders: {len(self.orders)}")

    def search_order(self):
        order = self.find_order(input("Order ID: ").strip())
        if order:
            order.display()
        else:
            print("Order not found.")

    def complete_order(self):
        order = self.find_order(input("Order ID to complete: ").strip())
        if order is None:
            print("Order not found.")
        elif input("Complete this order? (Y/N): ").strip().upper() == "Y":
            if order.complete_order():
                self.save_orders()  # Save AFTER changing the object.
                print("Order completed and saved.")
        else:
            print("Cancelled.")

    def view_by_status(self, status):
        found = False
        count = 0
        for order in self.orders:
            if order.status == status:
                order.display()
                found = True
                count += 1
        if not found:
            print(f"No {status.lower()} orders.")
        print(f"Total {status} orders: {count}")

    def start(self):
        while True:
            print("\n=== CAMPUS PRINTING SHOP ===")
            print("1. Add order\n2. View all\n3. Search by ID")
            print("4. Complete order\n5. View pending\n6. View completed\n7. Exit")
            choice = input("Choose 1-7: ").strip()
            if choice == "1":
                self.add_order()
            elif choice == "2":
                self.view_orders()
            elif choice == "3":
                self.search_order()
            elif choice == "4":
                self.complete_order()
            elif choice == "5":
                self.view_by_status("Pending")
            elif choice == "6":
                self.view_by_status("Completed")
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Invalid menu choice.")


shop = PrintingShop()
shop.start()
