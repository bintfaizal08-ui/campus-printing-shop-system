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
