import tkinter as tk
from tkinter import ttk, messagebox
from database import DB
from validation import Validation


# ===================== GUEST FRAME =====================
class GuestFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self._build()

    def _build(self):
        frm = tk.Frame(self)
        frm.pack(fill='x', padx=10, pady=10)

        tk.Label(frm, text='Name').grid(row=0, column=0)
        self.entry_name = tk.Entry(frm)
        self.entry_name.grid(row=0, column=1)

        tk.Label(frm, text='Phone').grid(row=1, column=0)
        self.entry_phone = tk.Entry(frm)
        self.entry_phone.grid(row=1, column=1)

        tk.Label(frm, text='Email').grid(row=2, column=0)
        self.entry_email = tk.Entry(frm)
        self.entry_email.grid(row=2, column=1)

        tk.Button(frm, text='Add', command=self.add_guest).grid(row=3, column=0)
        tk.Button(frm, text='Update', command=self.update_guest).grid(row=3, column=1)
        tk.Button(frm, text='Delete', command=self.delete_guest).grid(row=3, column=2)

        self.tree = ttk.Treeview(self, columns=("id", "name", "phone", "email"), show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("phone", text="Phone")
        self.tree.heading("email", text="Email")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.refresh()

    def refresh(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for gid, name, phone, email in DB.get_guests():
            self.tree.insert("", "end", values=(gid, name, phone, email))

    def add_guest(self):
        name = self.entry_name.get().strip()
        phone = self.entry_phone.get().strip()
        email = self.entry_email.get().strip()

        if not name:
            messagebox.showerror("Error", "Name is required")
            return
        if phone and not Validation.validate_phone(phone):
            messagebox.showerror("Error", "Invalid phone")
            return
        if email and not Validation.validate_email(email):
            messagebox.showerror("Error", "Invalid email")
            return

        DB.add_guest(name, phone, email)
        self.refresh()

    def update_guest(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select guest to update")
            return
        guest_id = self.tree.item(selected[0])["values"][0]

        name = self.entry_name.get().strip()
        phone = self.entry_phone.get().strip()
        email = self.entry_email.get().strip()

        if not name:
            messagebox.showerror("Error", "Name is required")
            return
        if phone and not Validation.validate_phone(phone):
            messagebox.showerror("Error", "Invalid phone")
            return
        if email and not Validation.validate_email(email):
            messagebox.showerror("Error", "Invalid email")
            return

        DB.update_guest(guest_id, name, phone, email)
        self.refresh()

    def delete_guest(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select guest to delete")
            return
        guest_id = self.tree.item(selected[0])["values"][0]

        if messagebox.askyesno("Confirm", "Delete this guest?"):
            DB.delete_guest(guest_id)
            self.refresh()

    def on_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        gid, name, phone, email = self.tree.item(selected[0])["values"]
        self.entry_name.delete(0, tk.END)
        self.entry_name.insert(0, name)
        self.entry_phone.delete(0, tk.END)
        self.entry_phone.insert(0, phone or "")
        self.entry_email.delete(0, tk.END)
        self.entry_email.insert(0, email or "")


# ===================== ROOM FRAME =====================
class RoomFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self._build()

    def _build(self):
        frm = tk.Frame(self)
        frm.pack(fill='x', padx=10, pady=10)

        tk.Label(frm, text='Room Number').grid(row=0, column=0)
        self.entry_number = tk.Entry(frm)
        self.entry_number.grid(row=0, column=1)

        tk.Label(frm, text='Type').grid(row=1, column=0)
        self.entry_type = tk.Entry(frm)
        self.entry_type.grid(row=1, column=1)

        tk.Label(frm, text='Price').grid(row=2, column=0)
        self.entry_price = tk.Entry(frm)
        self.entry_price.grid(row=2, column=1)

        tk.Button(frm, text='Add', command=self.add_room).grid(row=3, column=0)
        tk.Button(frm, text='Update', command=self.update_room).grid(row=3, column=1)
        tk.Button(frm, text='Delete', command=self.delete_room).grid(row=3, column=2)

        self.tree = ttk.Treeview(self, columns=("id", "number", "type", "price"), show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("number", text="Room Number")
        self.tree.heading("type", text="Type")
        self.tree.heading("price", text="Price")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.refresh()

    def refresh(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for rid, number, type_, price in DB.get_rooms():
            self.tree.insert("", "end", values=(rid, number, type_, price))

    def add_room(self):
        number = self.entry_number.get().strip()
        type_ = self.entry_type.get().strip()
        price = self.entry_price.get().strip()

        if not number or not type_ or not price:
            messagebox.showerror("Error", "All fields required")
            return
        try:
            price = float(price)
        except ValueError:
            messagebox.showerror("Error", "Invalid price")
            return

        DB.add_room(number, type_, price)
        self.refresh()

    def update_room(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select room to update")
            return
        room_id = self.tree.item(selected[0])["values"][0]

        number = self.entry_number.get().strip()
        type_ = self.entry_type.get().strip()
        price = self.entry_price.get().strip()

        if not number or not type_ or not price:
            messagebox.showerror("Error", "All fields required")
            return
        try:
            price = float(price)
        except ValueError:
            messagebox.showerror("Error", "Invalid price")
            return

        DB.update_room(room_id, number, type_, price)
        self.refresh()

    def delete_room(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select room to delete")
            return
        room_id = self.tree.item(selected[0])["values"][0]

        if messagebox.askyesno("Confirm", "Delete this room?"):
            DB.delete_room(room_id)
            self.refresh()

    def on_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        rid, number, type_, price = self.tree.item(selected[0])["values"]
        self.entry_number.delete(0, tk.END)
        self.entry_number.insert(0, number)
        self.entry_type.delete(0, tk.END)
        self.entry_type.insert(0, type_)
        self.entry_price.delete(0, tk.END)
        self.entry_price.insert(0, price)


# ===================== SERVICE FRAME =====================
class ServiceFrame(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self._build()

    def _build(self):
        frm = tk.Frame(self)
        frm.pack(fill='x', padx=10, pady=10)

        tk.Label(frm, text='Service Name').grid(row=0, column=0)
        self.entry_name = tk.Entry(frm)
        self.entry_name.grid(row=0, column=1)

        tk.Label(frm, text='Price').grid(row=1, column=0)
        self.entry_price = tk.Entry(frm)
        self.entry_price.grid(row=1, column=1)

        tk.Button(frm, text='Add', command=self.add_service).grid(row=2, column=0)
        tk.Button(frm, text='Update', command=self.update_service).grid(row=2, column=1)
        tk.Button(frm, text='Delete', command=self.delete_service).grid(row=2, column=2)

        self.tree = ttk.Treeview(self, columns=("id", "name", "price"), show="headings")
        self.tree.heading("id", text="ID")
        self.tree.heading("name", text="Name")
        self.tree.heading("price", text="Price")
        self.tree.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree.bind("<<TreeviewSelect>>", self.on_select)

        self.refresh()

    def refresh(self):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for sid, name, price in DB.get_services():
            self.tree.insert("", "end", values=(sid, name, price))

    def add_service(self):
        name = self.entry_name.get().strip()
        price = self.entry_price.get().strip()

        if not name or not price:
            messagebox.showerror("Error", "All fields required")
            return
        try:
            price = float(price)
        except ValueError:
            messagebox.showerror("Error", "Invalid price")
            return

        DB.add_service(name, price)
        self.refresh()

    def update_service(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select service to update")
            return
        service_id = self.tree.item(selected[0])["values"][0]

        name = self.entry_name.get().strip()
        price = self.entry_price.get().strip()

        if not name or not price:
            messagebox.showerror("Error", "All fields required")
            return
        try:
            price = float(price)
        except ValueError:
            messagebox.showerror("Error", "Invalid price")
            return

        DB.update_service(service_id, name, price)
        self.refresh()

    def delete_service(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Select service to delete")
            return
        service_id = self.tree.item(selected[0])["values"][0]

        if messagebox.askyesno("Confirm", "Delete this service?"):
            DB.delete_service(service_id)
            self.refresh()

    def on_select(self, event):
        selected = self.tree.selection()
        if not selected:
            return
        sid, name, price = self.tree.item(selected[0])["values"]
        self.entry_name.delete(0, tk.END)
        self.entry_name.insert(0, name)
        self.entry_price.delete(0, tk.END)
        self.entry_price.insert(0, price)


# ===================== APP MAIN =====================
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Hotel Management System")
        self.geometry("800x600")

        tab_control = ttk.Notebook(self)
        tab_control.pack(expand=1, fill="both")

        tab_control.add(GuestFrame(tab_control), text="Guests")
        tab_control.add(RoomFrame(tab_control), text="Rooms")
        tab_control.add(ServiceFrame(tab_control), text="Services")
