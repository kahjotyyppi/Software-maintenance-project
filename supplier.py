from tkinter import *
from tkinter import ttk, messagebox
import db_util

class SupplierManager:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+320+220")
        self.root.config(bg="white")
        self.root.resizable(False, False)
        self.root.focus_force()

        # ------------ all variables --------------
        self.var_search_by = StringVar()
        self.var_search_txt = StringVar()
        self.var_sup_invoice = StringVar()
        self.var_name = StringVar()
        self.var_contact = StringVar()
        
        # ---------- Search Frame -------------
        Label(self.root, text="Invoice No.", bg="white", font=("goudy old style", 15)).place(x=700, y=80)
        Entry(self.root, textvariable=self.var_search_txt, font=("goudy old style", 15), bg="lightyellow").place(x=850, y=80, width=160)
        Button(self.root, command=self.search, text="Search", font=("goudy old style", 15), bg="#4caf50", fg="white", cursor="hand2").place(x=980, y=79, width=100, height=28)

        # -------------- title ---------------
        Label(self.root, text="Supplier Details", font=("goudy old style", 20, "bold"), bg="#0f4d7d", fg="white").place(x=50, y=10, width=1000, height=40)

        # -------------- content ---------------
        # ---------- row 1 ----------------
        Label(self.root, text="Invoice No.", font=("goudy old style", 15), bg="white").place(x=50, y=80)
        Entry(self.root, textvariable=self.var_sup_invoice, font=("goudy old style", 15), bg="lightyellow").place(x=180, y=80, width=180)
        
        # ---------- row 2 ----------------
        Label(self.root, text="Name", font=("goudy old style", 15), bg="white").place(x=50, y=120)
        Entry(self.root, textvariable=self.var_name, font=("goudy old style", 15), bg="lightyellow").place(x=180, y=120, width=180)
        
        # ---------- row 3 ----------------
        Label(self.root, text="Contact", font=("goudy old style", 15), bg="white").place(x=50, y=160)
        Entry(self.root, textvariable=self.var_contact, font=("goudy old style", 15), bg="lightyellow").place(x=180, y=160, width=180)
        
        # ---------- row 4 ----------------
        Label(self.root, text="Description", font=("goudy old style", 15), bg="white").place(x=50, y=200)
        self.txt_desc = Text(self.root, font=("goudy old style", 15), bg="lightyellow")
        self.txt_desc.place(x=180, y=200, width=470, height=120)
        
        # -------------- buttons -----------------
        Button(self.root, text="Save", command=self.add, font=("goudy old style", 15), bg="#2196f3", fg="white", cursor="hand2").place(x=180, y=370, width=110, height=35)
        Button(self.root, text="Update", command=self.update, font=("goudy old style", 15), bg="#4caf50", fg="white", cursor="hand2").place(x=300, y=370, width=110, height=35)
        Button(self.root, text="Delete", command=self.delete, font=("goudy old style", 15), bg="#f44336", fg="white", cursor="hand2").place(x=420, y=370, width=110, height=35)
        Button(self.root, text="Clear", command=self.clear, font=("goudy old style", 15), bg="#607d8b", fg="white", cursor="hand2").place(x=540, y=370, width=110, height=35)

        # ------------ supplier details -------------
        sup_frame = Frame(self.root, bd=3, relief=RIDGE)
        sup_frame.place(x=700, y=120, width=380, height=350)

        scrolly = Scrollbar(sup_frame, orient=VERTICAL)
        scrollx = Scrollbar(sup_frame, orient=HORIZONTAL)
        
        self.supplier_table = ttk.Treeview(sup_frame, columns=("invoice", "name", "contact", "desc"), yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.supplier_table.xview)
        scrolly.config(command=self.supplier_table.yview)
        self.supplier_table.heading("invoice", text="Invoice")
        self.supplier_table.heading("name", text="Name")
        self.supplier_table.heading("contact", text="Contact")
        self.supplier_table.heading("desc", text="Description")
        self.supplier_table["show"] = "headings"
        self.supplier_table.column("invoice", width=90)
        self.supplier_table.column("name", width=100)
        self.supplier_table.column("contact", width=100)
        self.supplier_table.column("desc", width=100)
        
        self.supplier_table.pack(fill=BOTH, expand=1)
        self.supplier_table.bind("<ButtonRelease-1>", self.get_data)
        self.show()

    # -----------------------------------------------------------------------------------------------------
    def add(self):
        if self.var_sup_invoice.get() == "":
            messagebox.showerror("Error", "Invoice must be required", parent=self.root)
            return
        try:
            row = db_util.execute_query("SELECT * FROM supplier WHERE invoice=?", (self.var_sup_invoice.get(),), fetch=True)
            if row:
                messagebox.showerror("Error", "Invoice no. is already assigned", parent=self.root)
            else:
                db_util.execute_query(
                    "INSERT INTO supplier (invoice, name, contact, desc) VALUES (?,?,?,?)",
                    (self.var_sup_invoice.get(), self.var_name.get(), self.var_contact.get(), self.txt_desc.get('1.0', END).strip())
                )
                messagebox.showinfo("Success", "Supplier Added Successfully", parent=self.root)
                self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def show(self):
        try:
            rows = db_util.execute_query("SELECT * FROM supplier", fetch=True)
            self.supplier_table.delete(*self.supplier_table.get_children())
            for row in rows:
                self.supplier_table.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def get_data(self, ev):
        f = self.supplier_table.focus()
        content = (self.supplier_table.item(f))
        row = content['values']
        if row:
            self.var_sup_invoice.set(row[0])
            self.var_name.set(row[1])
            self.var_contact.set(row[2])
            self.txt_desc.delete('1.0', END)
            self.txt_desc.insert(END, row[3])

    def update(self):
        if self.var_sup_invoice.get() == "":
            messagebox.showerror("Error", "Invoice must be required", parent=self.root)
            return
        try:
            row = db_util.execute_query("SELECT * FROM supplier WHERE invoice=?", (self.var_sup_invoice.get(),), fetch=True)
            if not row:
                messagebox.showerror("Error", "Invalid Invoice No.", parent=self.root)
            else:
                db_util.execute_query(
                    "UPDATE supplier SET name=?, contact=?, desc=? WHERE invoice=?",
                    (self.var_name.get(), self.var_contact.get(), self.txt_desc.get('1.0', END).strip(), self.var_sup_invoice.get())
                )
                messagebox.showinfo("Success", "Supplier Updated Successfully", parent=self.root)
                self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def delete(self):
        if self.var_sup_invoice.get() == "":
            messagebox.showerror("Error", "Invoice No. must be required", parent=self.root)
            return
        try:
            row = db_util.execute_query("SELECT * FROM supplier WHERE invoice=?", (self.var_sup_invoice.get(),), fetch=True)
            if not row:
                messagebox.showerror("Error", "Invalid Invoice No.", parent=self.root)
            else:
                op = messagebox.askyesno("Confirm", "Do you really want to delete?", parent=self.root)
                if op:
                    db_util.execute_query("DELETE FROM supplier WHERE invoice=?", (self.var_sup_invoice.get(),))
                    messagebox.showinfo("Delete", "Supplier Deleted Successfully", parent=self.root)
                    self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def clear(self):
        self.var_sup_invoice.set("")
        self.var_name.set("")
        self.var_contact.set("")
        self.txt_desc.delete('1.0', END)
        self.var_search_txt.set("")
        self.show()

    def search(self):
        if self.var_search_txt.get() == "":
            messagebox.showerror("Error", "Invoice No. should be required", parent=self.root)
            return
        try:
            rows = db_util.execute_query("SELECT * FROM supplier WHERE invoice=?", (self.var_search_txt.get(),), fetch=True)
            if rows:
                self.supplier_table.delete(*self.supplier_table.get_children())
                self.supplier_table.insert('', END, values=rows[0])
            else:
                messagebox.showerror("Error", "No record found!!!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

if __name__ == "__main__":
    root = Tk()
    obj = SupplierManager(root)
    root.mainloop()