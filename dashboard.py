from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import time
import os
import db_util

from employee import EmployeeManager
from supplier import SupplierManager
from category import CategoryManager
from product import ProductManager
from sales import SalesManager

# ------------------ BASE PATH SETUP ------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "images")
BILL_DIR = os.path.join(BASE_DIR, "bill")

os.makedirs(BILL_DIR, exist_ok=True)
# ---------------------------------------------------

class IMS:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1350x700+110+80")
        self.root.resizable(False, False)
        self.root.config(bg="white")

        # ------------- title --------------
        self.icon_title = PhotoImage(file=os.path.join(IMAGE_DIR, "logo1.png"))
        Label(
            self.root, text="Inventory Management System", image=self.icon_title, compound=LEFT,
            font=("times new roman", 40, "bold"), bg="#010c48", fg="white", anchor="w", padx=20
        ).place(x=0, y=0, relwidth=1, height=70)

        # ------------ logout button -----------
        Button(
            self.root, text="Logout", font=("times new roman", 15, "bold"),
            bg="yellow", cursor="hand2"
        ).place(x=1150, y=10, height=50, width=150)

        # ------------ clock -----------------
        self.lbl_clock = Label(
            self.root, text="Welcome to Inventory Management System\t\t Date: DD:MM:YYYY\t\t Time: HH:MM:SS",
            font=("times new roman", 15), bg="#4d636d", fg="white"
        )
        self.lbl_clock.place(x=0, y=70, relwidth=1, height=30)

        # ---------------- left menu ---------------
        self.menu_logo = Image.open(os.path.join(IMAGE_DIR, "menu_im.png")).resize((200, 200))
        self.menu_logo = ImageTk.PhotoImage(self.menu_logo)

        left_menu = Frame(self.root, bd=2, relief=RIDGE, bg="white")
        left_menu.place(x=0, y=102, width=200, height=565)

        Label(left_menu, image=self.menu_logo).pack(side=TOP, fill=X)
        Label(left_menu, text="Menu", font=("times new roman", 20), bg="#009688").pack(side=TOP, fill=X)

        self.icon_side = PhotoImage(file=os.path.join(IMAGE_DIR, "side.png"))

        Button(left_menu, text="Employee", command=self.employee, image=self.icon_side, compound=LEFT, padx=5, anchor="w", font=("times new roman", 20, "bold"), bg="white", bd=3, cursor="hand2").pack(side=TOP, fill=X)
        Button(left_menu, text="Supplier", command=self.supplier, image=self.icon_side, compound=LEFT, padx=5, anchor="w", font=("times new roman", 20, "bold"), bg="white", bd=3, cursor="hand2").pack(side=TOP, fill=X)
        Button(left_menu, text="Category", command=self.category, image=self.icon_side, compound=LEFT, padx=5, anchor="w", font=("times new roman", 20, "bold"), bg="white", bd=3, cursor="hand2").pack(side=TOP, fill=X)
        Button(left_menu, text="Products", command=self.product, image=self.icon_side, compound=LEFT, padx=5, anchor="w", font=("times new roman", 20, "bold"), bg="white", bd=3, cursor="hand2").pack(side=TOP, fill=X)
        Button(left_menu, text="Sales", command=self.sales, image=self.icon_side, compound=LEFT, padx=5, anchor="w", font=("times new roman", 20, "bold"), bg="white", bd=3, cursor="hand2").pack(side=TOP, fill=X)
        Button(left_menu, text="Exit", image=self.icon_side, compound=LEFT, padx=5, anchor="w", font=("times new roman", 20, "bold"), bg="white", bd=3, cursor="hand2", command=self.root.destroy).pack(side=TOP, fill=X)

        # ----------- content ----------------
        self.lbl_employee = Label(self.root, text="Total Employee\n{ 0 }", bd=5, relief=RIDGE, bg="#33bbf9", fg="white", font=("goudy old style", 20, "bold"))
        self.lbl_employee.place(x=300, y=120, height=150, width=300)

        self.lbl_supplier = Label(self.root, text="Total Supplier\n{ 0 }", bd=5, relief=RIDGE, bg="#ff5722", fg="white", font=("goudy old style", 20, "bold"))
        self.lbl_supplier.place(x=650, y=120, height=150, width=300)

        self.lbl_category = Label(self.root, text="Total Category\n{ 0 }", bd=5, relief=RIDGE, bg="#009688", fg="white", font=("goudy old style", 20, "bold"))
        self.lbl_category.place(x=1000, y=120, height=150, width=300)

        self.lbl_product = Label(self.root, text="Total Product\n{ 0 }", bd=5, relief=RIDGE, bg="#607d8b", fg="white", font=("goudy old style", 20, "bold"))
        self.lbl_product.place(x=300, y=300, height=150, width=300)

        self.lbl_sales = Label(self.root, text="Total Sales\n{ 0 }", bd=5, relief=RIDGE, bg="#ffc107", fg="white", font=("goudy old style", 20, "bold"))
        self.lbl_sales.place(x=650, y=300, height=150, width=300)

        # ------------ footer -----------------
        Label(self.root, text="IMS-Inventory Management System", font=("times new roman", 12), bg="#4d636d", fg="white").pack(side=BOTTOM, fill=X)

        self.update_content()

    # -------------- functions ----------------
    def employee(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = EmployeeManager(self.new_win)

    def supplier(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = SupplierManager(self.new_win)

    def category(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = CategoryManager(self.new_win)

    def product(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = ProductManager(self.new_win)

    def sales(self):
        self.new_win = Toplevel(self.root)
        self.new_obj = SalesManager(self.new_win)

    def update_content(self):
        try:
            # Using db_util to fetch counts
            product_count = len(db_util.execute_query("SELECT * FROM product", fetch=True))
            self.lbl_product.config(text=f"Total Product\n[ {product_count} ]")

            category_count = len(db_util.execute_query("SELECT * FROM category", fetch=True))
            self.lbl_category.config(text=f"Total Category\n[ {category_count} ]")

            employee_count = len(db_util.execute_query("SELECT * FROM employee", fetch=True))
            self.lbl_employee.config(text=f"Total Employee\n[ {employee_count} ]")

            supplier_count = len(db_util.execute_query("SELECT * FROM supplier", fetch=True))
            self.lbl_supplier.config(text=f"Total Supplier\n[ {supplier_count} ]")

            bill_count = len(os.listdir(BILL_DIR))
            self.lbl_sales.config(text=f"Total Sales\n[ {bill_count} ]")

            time_ = time.strftime("%I:%M:%S")
            date_ = time.strftime("%d-%m-%Y")
            self.lbl_clock.config(text=f"Welcome to Inventory Management System\t\t Date: {date_}\t\t Time: {time_}")
            self.lbl_clock.after(200, self.update_content)

        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}", parent=self.root)


if __name__ == "__main__":
    root = Tk()
    obj = IMS(root)
    root.mainloop()