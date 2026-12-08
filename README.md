# Campus Printing Shop System

A Python OOP program that helps a campus printing shop record print jobs, calculate prices and track order status.

## About the project

This menu-based program lets users add orders, view all orders, search by order ID, mark pending orders as completed, and list pending or completed orders. Black-and-white printing costs 2 THB per page and colour costs 5 THB per page.

## Classes

The program uses two classes. `PrintOrder` represents a single printing job, while `PrintingShop` manages the list of orders and the menu. Orders are saved in `orders.txt`, so they remain available after the program is restarted.

## How to run

1. Keep `main.py` and `orders.txt` in the same folder.
2. Open a terminal in that folder.
3. Type `python main.py`

## Student A: Khadeejah

**Change:** Added a total order count to `view_orders()` in `main.py`.

**Line added:**
`print(f"Total orders: {len(self.orders)}")`

**What it does:** After all orders are displayed, it prints how many orders are in the list. `len(self.orders)` counts the items in the list. The line sits after the loop so the total prints once, not after every order.

**Tested:** Added a third order, chose option 2, and the program showed `Total orders: 3`.

## Student B – Zar Lwin Htet

Order Confirmation Message

### Modification

I modified the add_order() method in the PrintingShop class by adding an extra confirmation message after saving a new order.

### Added Code

```python
print(f"Order {new_id} has been successfully saved.")
```

### Purpose

This improvement informs users that their printing order has been successfully saved to orders.txt.

### Testing Result

- Student name: Mali
- Printing type: BW
- Number of pages: 4
- Total price: 8 THB
- Output: Order O003 has been successfully saved.

The modification was tested successfully without affecting the original system features.

Student C – Nyan Win Tun

Order Count by Status
Modification

I modified the view_by_status() method in the PrintingShop class by adding a counter to calculate the number of orders matching the selected status.

Added Code

count = 0

count += 1

print(f"Total {status} orders: {count}")

Purpose

This modification helps users quickly identify the total number of Pending and Completed printing orders.

Testing Results

Initial Pending orders: 1

Initial Completed orders: 1

Pending orders after adding a new order: 2

Explanation

The counter starts at zero and increases by one whenever an order matches the selected status. After checking all orders, the program displays the total number of matching orders.