import tkinter as tk
from database import connect

def edit_page(root, show_home, record):
    conn = connect()
    c = conn.cursor()
    rid, name, flight, dep, dest, date, seat = record

    e1 = tk.Entry(root); e1.insert(0, name); e1.pack()
    e2 = tk.Entry(root); e2.insert(0, flight); e2.pack()
    e3 = tk.Entry(root); e3.insert(0, dep); e3.pack()
    e4 = tk.Entry(root); e4.insert(0, dest); e4.pack()
    e5 = tk.Entry(root); e5.insert(0, date); e5.pack()
    e6 = tk.Entry(root); e6.insert(0, seat); e6.pack()

    def update():
        c.execute("UPDATE reservations SET name=?, flight_number=?, departure=?, destination=?, date=?, seat_number=? WHERE id=?",
                  (e1.get(), e2.get(), e3.get(), e4.get(), e5.get(), e6.get(), rid))
        conn.commit()
        show_home()

    tk.Button(root, text="Update", command=update).pack()
    tk.Button(root, text="Back", command=show_home).pack()
