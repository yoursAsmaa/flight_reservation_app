import tkinter as tk
from booking import booking_page
from reservations import reservations_page

def home_page(root):
    def show_booking():
        for widget in root.winfo_children(): widget.destroy()
        booking_page(root, lambda: home_page(root))

    def show_reservations():
        for widget in root.winfo_children(): widget.destroy()
        reservations_page(root, lambda: home_page(root))

    tk.Label(root, text="Flight Reservation System", font=("Arial", 16)).pack(pady=20)
    tk.Button(root, text="Book Flight", command=show_booking, width=20).pack(pady=10)
    tk.Button(root, text="View Reservations", command=show_reservations, width=20).pack(pady=10)
