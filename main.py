import tkinter as tk
from home import home_page

root = tk.Tk()
root.title("Flight Reservation")
root.geometry("400x500")

home_page(root)

root.mainloop()
