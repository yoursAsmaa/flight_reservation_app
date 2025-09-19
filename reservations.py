import tkinter as tk
from database import connect
from edit_reservation import edit_page

def reservations_page(root, show_home):
    conn = connect()
    c = conn.cursor()

    listbox = tk.Listbox(root, width=100)
    listbox.pack()

    def load_data():
        listbox.delete(0,'end')
        for row in c.execute("SELECT * FROM reservations"):
            listbox.insert('end', row)
    load_data()

    def delete():
        sel = listbox.curselection()
        if sel:
            rid = listbox.get(sel[0])[0]
            c.execute("DELETE FROM reservations WHERE id=?", (rid,))
            conn.commit()
            load_data()

    def edit():
        sel = listbox.curselection()
        if sel:
            record = listbox.get(sel[0])
            for widget in root.winfo_children(): widget.destroy()
            edit_page(root, show_home, record)

    tk.Button(root, text="Delete", command=delete).pack()
    tk.Button(root, text="Edit", command=edit).pack()
    tk.Button(root, text="Back", command=show_home).pack()
