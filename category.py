from tkinter import *
from PIL import Image, ImageTk
from tkinter import ttk, messagebox
import os
import db_util

# ------------------ BASE PATH SETUP ------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "images")

class CategoryManager:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+320+220")
        self.root.config(bg="white")
        self.root.resizable(False, False)
        self.root.focus_force()

        # ------------ variables -------------
        self.var_cat_id = StringVar()
        self.var_name = StringVar()
        
        # --------------- title ---------------------
        lbl_title = Label(self.root, text="Manage Product Category", font=("goudy old style", 30), bg="#184a45", fg="white", bd=3, relief=RIDGE).pack(side=TOP, fill=X, padx=10, pady=20)
        
        lbl_mame = Label(self.root, text="Enter Category Name", font=("goudy old style", 30), bg="white").place(x=50, y=100)
        txt_mame = Entry(self.root, textvariable=self.var_name, bg="lightyellow", font=("goudy old style", 18)).place(x=50, y=170, width=300)

        btn_add = Button(self.root, text="ADD", command=self.add, font=("goudy old style", 15), bg="#4caf50", fg="white", cursor="hand2").place(x=360, y=170, width=150, height=30)
        btn_delete = Button(self.root, text="Delete", command=self.delete, font=("goudy old style", 15), bg="red", fg="white", cursor="hand2").place(x=520, y=170, width=150, height=30)

        # ------------ category details -------------
        cat_frame = Frame(self.root, bd=3, relief=RIDGE)
        cat_frame.place(x=700, y=100, width=380, height=100)

        scrolly = Scrollbar(cat_frame, orient=VERTICAL)
        scrollx = Scrollbar(cat_frame, orient=HORIZONTAL)
        
        self.category_table = ttk.Treeview(cat_frame, columns=("cid", "name"), yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.category_table.xview)
        scrolly.config(command=self.category_table.yview)
        self.category_table.heading("cid", text="C ID")
        self.category_table.heading("name", text="Name")
        self.category_table["show"] = "headings"
        self.category_table.column("cid", width=90)
        self.category_table.column("name", width=100)
        
        self.category_table.pack(fill=BOTH, expand=1)
        self.category_table.bind("<ButtonRelease-1>", self.get_data)
        self.show()

        # ----------------- images ---------------------
        self.im1 = Image.open(os.path.join(IMAGE_DIR, "cat.jpg"))
        self.im1 = self.im1.resize((500, 250))
        self.im1 = ImageTk.PhotoImage(self.im1)
        self.lbl_im1 = Label(self.root, image=self.im1, bd=2, relief=RAISED)
        self.lbl_im1.place(x=50, y=220)

        self.im2 = Image.open(os.path.join(IMAGE_DIR, "category.jpg"))
        self.im2 = self.im2.resize((500, 250))
        self.im2 = ImageTk.PhotoImage(self.im2)
        self.lbl_im2 = Label(self.root, image=self.im2, bd=2, relief=RAISED)
        self.lbl_im2.place(x=580, y=220)

    # ----------------------------------------------------------------------------------
    def add(self):
        if self.var_name.get() == "":
            messagebox.showerror("Error", "Category Name must be required", parent=self.root)
            return
        try:
            row = db_util.execute_query("SELECT * FROM category WHERE name=?", (self.var_name.get(),), fetch=True)
            if row:
                messagebox.showerror("Error", "Category already present", parent=self.root)
            else:
                db_util.execute_query("INSERT INTO category (name) VALUES (?)", (self.var_name.get(),))
                messagebox.showinfo("Success", "Category Added Successfully", parent=self.root)
                self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def show(self):
        try:
            rows = db_util.execute_query("SELECT * FROM category", fetch=True)
            self.category_table.delete(*self.category_table.get_children())
            for row in rows:
                self.category_table.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def clear(self):
        self.var_name.set("")
        self.show()

    def get_data(self, ev):
        f = self.category_table.focus()
        content = (self.category_table.item(f))
        row = content['values']
        if row:
            self.var_cat_id.set(row[0])
            self.var_name.set(row[1])
    
    def delete(self):
        if self.var_cat_id.get() == "":
            messagebox.showerror("Error", "Category name must be required", parent=self.root)
            return
        try:
            row = db_util.execute_query("SELECT * FROM category WHERE cid=?", (self.var_cat_id.get(),), fetch=True)
            if not row:
                messagebox.showerror("Error", "Invalid Category Name", parent=self.root)
            else:
                op = messagebox.askyesno("Confirm", "Do you really want to delete?", parent=self.root)
                if op:
                    db_util.execute_query("DELETE FROM category WHERE cid=?", (self.var_cat_id.get(),))
                    messagebox.showinfo("Delete", "Category Deleted Successfully", parent=self.root)
                    self.clear()
                    self.var_cat_id.set("")
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

if __name__ == "__main__":
    root = Tk()
    obj = CategoryManager(root)
    root.mainloop()