import tkinter as tk
from database import connect

def booking_page(root, show_home):
    conn = connect()
    c = conn.cursor()

    def save():
        c.execute("INSERT INTO reservations(name, flight_number, departure, destination, date, seat_number) VALUES (?,?,?,?,?,?)",
                  (e1.get(), e2.get(), e3.get(), e4.get(), e5.get(), e6.get()))
        conn.commit()
        for e in [e1,e2,e3,e4,e5,e6]:
            e.delete(0,'end')

    tk.Label(root, text="Name").pack()
    e1 = tk.Entry(root); e1.pack()
    tk.Label(root, text="Flight Number").pack()
    e2 = tk.Entry(root); e2.pack()
    tk.Label(root, text="Departure").pack()
    e3 = tk.Entry(root); e3.pack()
    tk.Label(root, text="Destination").pack()
    e4 = tk.Entry(root); e4.pack()
    tk.Label(root, text="Date").pack()
    e5 = tk.Entry(root); e5.pack()
    tk.Label(root, text="Seat Number").pack()
    e6 = tk.Entry(root); e6.pack()

    tk.Button(root, text="Save", command=save).pack()
    tk.Button(root, text="Back", command=show_home).pack()
