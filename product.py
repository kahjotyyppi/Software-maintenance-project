from tkinter import *
from tkinter import ttk, messagebox
import db_util

class ProductManager:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+320+220")
        self.root.config(bg="white")
        self.root.resizable(False, False)
        self.root.focus_force()

        # ---------------------------------------
        # ----------- variables -------------
        self.var_cat = StringVar()
        self.cat_list = []
        self.sup_list = []
        self.fetch_cat_sup()
        
        self.var_pid = StringVar()
        self.var_sup = StringVar()
        self.var_name = StringVar()
        self.var_price = StringVar()
        self.var_qty = StringVar()
        self.var_status = StringVar()
        self.var_search_by = StringVar()
        self.var_search_txt = StringVar()

        product_frame_bg = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        product_frame_bg.place(x=10, y=10, width=450, height=480)

        # ------------ title --------------
        Label(product_frame_bg, text="Manage Product Details", font=("goudy old style", 18), bg="#0f4d7d", fg="white").pack(side=TOP, fill=X)

        Label(product_frame_bg, text="Category", font=("goudy old style", 18), bg="white").place(x=30, y=60)
        Label(product_frame_bg, text="Supplier", font=("goudy old style", 18), bg="white").place(x=30, y=110)
        Label(product_frame_bg, text="Name", font=("goudy old style", 18), bg="white").place(x=30, y=160)
        Label(product_frame_bg, text="Price", font=("goudy old style", 18), bg="white").place(x=30, y=210)
        Label(product_frame_bg, text="Quantity", font=("goudy old style", 18), bg="white").place(x=30, y=260)
        Label(product_frame_bg, text="Status", font=("goudy old style", 18), bg="white").place(x=30, y=310)

        cmb_cat = ttk.Combobox(product_frame_bg, textvariable=self.var_cat, values=self.cat_list, state='readonly', justify=CENTER, font=("goudy old style", 15))
        cmb_cat.place(x=150, y=60, width=200)
        cmb_cat.current(0)

        cmb_sup = ttk.Combobox(product_frame_bg, textvariable=self.var_sup, values=self.sup_list, state='readonly', justify=CENTER, font=("goudy old style", 15))
        cmb_sup.place(x=150, y=110, width=200)
        cmb_sup.current(0)

        Entry(product_frame_bg, textvariable=self.var_name, font=("goudy old style", 15), bg="lightyellow").place(x=150, y=160, width=200)
        Entry(product_frame_bg, textvariable=self.var_price, font=("goudy old style", 15), bg="lightyellow").place(x=150, y=210, width=200)
        Entry(product_frame_bg, textvariable=self.var_qty, font=("goudy old style", 15), bg="lightyellow").place(x=150, y=260, width=200)

        cmb_status = ttk.Combobox(product_frame_bg, textvariable=self.var_status, values=("Active", "Inactive"), state='readonly', justify=CENTER, font=("goudy old style", 15))
        cmb_status.place(x=150, y=310, width=200)
        cmb_status.current(0)

        # -------------- buttons -----------------
        Button(product_frame_bg, text="Save", command=self.add, font=("goudy old style", 15), bg="#2196f3", fg="white", cursor="hand2").place(x=10, y=400, width=100, height=40)
        Button(product_frame_bg, text="Update", command=self.update, font=("goudy old style", 15), bg="#4caf50", fg="white", cursor="hand2").place(x=120, y=400, width=100, height=40)
        Button(product_frame_bg, text="Delete", command=self.delete, font=("goudy old style", 15), bg="#f44336", fg="white", cursor="hand2").place(x=230, y=400, width=100, height=40)
        Button(product_frame_bg, text="Clear", command=self.clear, font=("goudy old style", 15), bg="#607d8b", fg="white", cursor="hand2").place(x=340, y=400, width=100, height=40)

        # ---------- Search Frame -------------
        search_frame = LabelFrame(self.root, text="Search Product", font=("goudy old style", 12, "bold"), bd=2, relief=RIDGE, bg="white")
        search_frame.place(x=480, y=10, width=600, height=80)

        # ------------ options ----------------
        cmb_search = ttk.Combobox(search_frame, textvariable=self.var_search_by, values=("Select", "Category", "Supplier", "Name"), state='readonly', justify=CENTER, font=("goudy old style", 15))
        cmb_search.place(x=10, y=10, width=180)
        cmb_search.current(0)

        Entry(search_frame, textvariable=self.var_search_txt, font=("goudy old style", 15), bg="lightyellow").place(x=200, y=10)
        Button(search_frame, text="Search", command=self.search, font=("goudy old style", 15), bg="#4caf50", fg="white", cursor="hand2").place(x=410, y=9, width=150, height=30)

        # ------------ product details -------------
        product_frame = Frame(self.root, bd=3, relief=RIDGE)
        product_frame.place(x=480, y=100, width=600, height=390)

        scrolly = Scrollbar(product_frame, orient=VERTICAL)
        scrollx = Scrollbar(product_frame, orient=HORIZONTAL)
        
        self.product_table = ttk.Treeview(product_frame, columns=("pid", "Category", "Supplier", "name", "price", "qty", "status"), yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.product_table.xview)
        scrolly.config(command=self.product_table.yview)
        
        headings = [("pid", "P ID", 90), ("Category", "Category", 100), ("Supplier", "Supplier", 100),
                    ("name", "Name", 100), ("price", "Price", 100), ("qty", "Quantity", 100), ("status", "Status", 100)]
        
        self.product_table["show"] = "headings"
        for col, text, width in headings:
            self.product_table.heading(col, text=text)
            self.product_table.column(col, width=width)
        
        self.product_table.pack(fill=BOTH, expand=1)
        self.product_table.bind("<ButtonRelease-1>", self.get_data)
        self.show()

    # -----------------------------------------------------------------------------------------------------
    def fetch_cat_sup(self):
        self.cat_list = ["Empty", "Select"]
        self.sup_list = ["Empty", "Select"]
        try:
            cats = db_util.execute_query("SELECT name FROM category", fetch=True)
            if cats:
                self.cat_list = ["Select"] + [i[0] for i in cats]
                
            sups = db_util.execute_query("SELECT name FROM supplier", fetch=True)
            if sups:
                self.sup_list = ["Select"] + [i[0] for i in sups]
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def add(self):
        if self.var_cat.get() in ("Select", "Empty") or self.var_sup.get() in ("Select", "Empty"):
            messagebox.showerror("Error", "All fields are required", parent=self.root)
            return
        try:
            row = db_util.execute_query("SELECT * FROM product WHERE name=?", (self.var_name.get(),), fetch=True)
            if row:
                messagebox.showerror("Error", "Product already present", parent=self.root)
            else:
                db_util.execute_query(
                    "INSERT INTO product (Category, Supplier, name, price, qty, status) VALUES (?,?,?,?,?,?)",
                    (self.var_cat.get(), self.var_sup.get(), self.var_name.get(),
                     self.var_price.get(), self.var_qty.get(), self.var_status.get())
                )
                messagebox.showinfo("Success", "Product Added Successfully", parent=self.root)
                self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def show(self):
        try:
            rows = db_util.execute_query("SELECT * FROM product", fetch=True)
            self.product_table.delete(*self.product_table.get_children())
            for row in rows:
                self.product_table.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def get_data(self, ev):
        f = self.product_table.focus()
        content = (self.product_table.item(f))
        row = content['values']
        if row:
            self.var_pid.set(row[0])
            self.var_cat.set(row[1])
            self.var_sup.set(row[2])
            self.var_name.set(row[3])
            self.var_price.set(row[4])
            self.var_qty.set(row[5])
            self.var_status.set(row[6])

    def update(self):
        if self.var_pid.get() == "":
            messagebox.showerror("Error", "Please select product from list", parent=self.root)
            return
        try:
            row = db_util.execute_query("SELECT * FROM product WHERE pid=?", (self.var_pid.get(),), fetch=True)
            if not row:
                messagebox.showerror("Error", "Invalid Product", parent=self.root)
            else:
                db_util.execute_query(
                    "UPDATE product SET Category=?, Supplier=?, name=?, price=?, qty=?, status=? WHERE pid=?",
                    (self.var_cat.get(), self.var_sup.get(), self.var_name.get(),
                     self.var_price.get(), self.var_qty.get(), self.var_status.get(), self.var_pid.get())
                )
                messagebox.showinfo("Success", "Product Updated Successfully", parent=self.root)
                self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def delete(self):
        if self.var_pid.get() == "":
            messagebox.showerror("Error", "Select Product from the list", parent=self.root)
            return
        try:
            row = db_util.execute_query("SELECT * FROM product WHERE pid=?", (self.var_pid.get(),), fetch=True)
            if not row:
                messagebox.showerror("Error", "Invalid Product", parent=self.root)
            else:
                op = messagebox.askyesno("Confirm", "Do you really want to delete?", parent=self.root)
                if op:
                    db_util.execute_query("DELETE FROM product WHERE pid=?", (self.var_pid.get(),))
                    messagebox.showinfo("Delete", "Product Deleted Successfully", parent=self.root)
                    self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def clear(self):
        self.var_cat.set("Select")
        self.var_sup.set("Select")
        self.var_name.set("")
        self.var_price.set("")
        self.var_qty.set("")
        self.var_status.set("Active")
        self.var_pid.set("")
        self.var_search_by.set("Select")
        self.var_search_txt.set("")
        self.show()

    def search(self):
        search_by = self.var_search_by.get()
        search_txt = self.var_search_txt.get()
        
        if search_by == "Select":
            messagebox.showerror("Error", "Select Search By option", parent=self.root)
            return
        if search_txt == "":
            messagebox.showerror("Error", "Search input should be required", parent=self.root)
            return
            
        try:
            valid_columns = {"Category": "Category", "Supplier": "Supplier", "Name": "name"}
            if search_by in valid_columns:
                db_col = valid_columns[search_by]
                query = f"SELECT * FROM product WHERE {db_col} LIKE ?"
                rows = db_util.execute_query(query, (f"%{search_txt}%",), fetch=True)
                
                if rows:
                    self.product_table.delete(*self.product_table.get_children())
                    for row in rows:
                        self.product_table.insert('', END, values=row)
                else:
                    messagebox.showerror("Error", "No record found!!!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

if __name__ == "__main__":
    root = Tk()
    obj = ProductManager(root)
    root.mainloop()