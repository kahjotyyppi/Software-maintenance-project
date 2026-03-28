from tkinter import *
from tkinter import ttk, messagebox
import db_util  # Import the new database utility

class EmployeeManager:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1100x500+320+220")
        self.root.config(bg="white")
        self.root.resizable(False, False)
        self.root.focus_force()

        # ------------ all variables --------------
        self.var_search_by = StringVar()
        self.var_search_txt = StringVar()
        self.var_emp_id = StringVar()
        self.var_gender = StringVar()
        self.var_contact = StringVar()
        self.var_name = StringVar()
        self.var_dob = StringVar()
        self.var_doj = StringVar()
        self.var_email = StringVar()
        self.var_pass = StringVar()
        self.var_utype = StringVar()
        self.var_salary = StringVar()

        # ---------- Search Frame -------------
        search_frame = LabelFrame(self.root, text="Search Employee", font=("goudy old style", 12, "bold"), bd=2, relief=RIDGE, bg="white")
        search_frame.place(x=250, y=20, width=600, height=70)

        # ------------ options ----------------
        cmb_search = ttk.Combobox(search_frame, textvariable=self.var_search_by, values=("Select", "Email", "Name", "Contact"), state='readonly', justify=CENTER, font=("goudy old style", 15))
        cmb_search.place(x=10, y=10, width=180)
        cmb_search.current(0)

        txt_search = Entry(search_frame, textvariable=self.var_search_txt, font=("goudy old style", 15), bg="lightyellow")
        txt_search.place(x=200, y=10)
        btn_search = Button(search_frame, command=self.search, text="Search", font=("goudy old style", 15), bg="#4caf50", fg="white", cursor="hand2")
        btn_search.place(x=410, y=9, width=150, height=30)

        # -------------- title ---------------
        title = Label(self.root, text="Employee Details", font=("goudy old style", 15), bg="#0f4d7d", fg="white")
        title.place(x=50, y=100, width=1000)

        # -------------- content ---------------
        # ---------- row 1 ----------------
        Label(self.root, text="Emp ID", font=("goudy old style", 15), bg="white").place(x=50, y=150)
        Label(self.root, text="Gender", font=("goudy old style", 15), bg="white").place(x=350, y=150)
        Label(self.root, text="Contact", font=("goudy old style", 15), bg="white").place(x=750, y=150)

        Entry(self.root, textvariable=self.var_emp_id, font=("goudy old style", 15), bg="lightyellow").place(x=150, y=150, width=180)
        cmb_gender = ttk.Combobox(self.root, textvariable=self.var_gender, values=("Select", "Male", "Female", "Other"), state='readonly', justify=CENTER, font=("goudy old style", 15))
        cmb_gender.place(x=500, y=150, width=180)
        cmb_gender.current(0)
        Entry(self.root, textvariable=self.var_contact, font=("goudy old style", 15), bg="lightyellow").place(x=850, y=150, width=180)

        # ---------- row 2 ----------------
        Label(self.root, text="Name", font=("goudy old style", 15), bg="white").place(x=50, y=190)
        Label(self.root, text="D.O.B.", font=("goudy old style", 15), bg="white").place(x=350, y=190)
        Label(self.root, text="D.O.J.", font=("goudy old style", 15), bg="white").place(x=750, y=190)

        Entry(self.root, textvariable=self.var_name, font=("goudy old style", 15), bg="lightyellow").place(x=150, y=190, width=180)
        Entry(self.root, textvariable=self.var_dob, font=("goudy old style", 15), bg="lightyellow").place(x=500, y=190, width=180)
        Entry(self.root, textvariable=self.var_doj, font=("goudy old style", 15), bg="lightyellow").place(x=850, y=190, width=180)

        # ---------- row 3 ----------------
        Label(self.root, text="Email", font=("goudy old style", 15), bg="white").place(x=50, y=230)
        Label(self.root, text="Password", font=("goudy old style", 15), bg="white").place(x=350, y=230)
        Label(self.root, text="User Type", font=("goudy old style", 15), bg="white").place(x=750, y=230)

        Entry(self.root, textvariable=self.var_email, font=("goudy old style", 15), bg="lightyellow").place(x=150, y=230, width=180)
        Entry(self.root, textvariable=self.var_pass, font=("goudy old style", 15), bg="lightyellow").place(x=500, y=230, width=180)
        cmb_utype = ttk.Combobox(self.root, textvariable=self.var_utype, values=("Admin", "Employee"), state='readonly', justify=CENTER, font=("goudy old style", 15))
        cmb_utype.place(x=850, y=230, width=180)
        cmb_utype.current(0)
        
        # ---------- row 4 ----------------
        Label(self.root, text="Address", font=("goudy old style", 15), bg="white").place(x=50, y=270)
        Label(self.root, text="Salary", font=("goudy old style", 15), bg="white").place(x=500, y=270)

        self.txt_address = Text(self.root, font=("goudy old style", 15), bg="lightyellow")
        self.txt_address.place(x=150, y=270, width=300, height=60)
        Entry(self.root, textvariable=self.var_salary, font=("goudy old style", 15), bg="lightyellow").place(x=600, y=270, width=180)
        
        # -------------- buttons -----------------
        Button(self.root, text="Save", command=self.add, font=("goudy old style", 15), bg="#2196f3", fg="white", cursor="hand2").place(x=500, y=305, width=110, height=28)
        Button(self.root, text="Update", command=self.update, font=("goudy old style", 15), bg="#4caf50", fg="white", cursor="hand2").place(x=620, y=305, width=110, height=28)
        Button(self.root, text="Delete", command=self.delete, font=("goudy old style", 15), bg="#f44336", fg="white", cursor="hand2").place(x=740, y=305, width=110, height=28)
        Button(self.root, text="Clear", command=self.clear, font=("goudy old style", 15), bg="#607d8b", fg="white", cursor="hand2").place(x=860, y=305, width=110, height=28)

        # ------------ employee details -------------
        emp_frame = Frame(self.root, bd=3, relief=RIDGE)
        emp_frame.place(x=0, y=350, relwidth=1, height=150)

        scrolly = Scrollbar(emp_frame, orient=VERTICAL)
        scrollx = Scrollbar(emp_frame, orient=HORIZONTAL)
        
        self.employee_table = ttk.Treeview(emp_frame, columns=("eid", "name", "email", "gender", "contact", "dob", "doj", "pass", "utype", "address", "salary"), yscrollcommand=scrolly.set, xscrollcommand=scrollx.set)
        scrollx.pack(side=BOTTOM, fill=X)
        scrolly.pack(side=RIGHT, fill=Y)
        scrollx.config(command=self.employee_table.xview)
        scrolly.config(command=self.employee_table.yview)
        
        headings = [("eid", "EMP ID", 90), ("name", "Name", 100), ("email", "Email", 100), 
                    ("gender", "Gender", 100), ("contact", "Contact", 100), ("dob", "D.O.B", 100), 
                    ("doj", "D.O.J", 100), ("pass", "Password", 100), ("utype", "User Type", 100), 
                    ("address", "Address", 100), ("salary", "Salary", 100)]
        
        self.employee_table["show"] = "headings"
        for col, text, width in headings:
            self.employee_table.heading(col, text=text)
            self.employee_table.column(col, width=width)
        
        self.employee_table.pack(fill=BOTH, expand=1)
        self.employee_table.bind("<ButtonRelease-1>", self.get_data)
        self.show()

    # -----------------------------------------------------------------------------------------------------
    def add(self):
        if self.var_emp_id.get() == "":
            messagebox.showerror("Error", "Employee ID must be required", parent=self.root)
            return

        try:
            row = db_util.execute_query("SELECT * FROM employee WHERE eid=?", (self.var_emp_id.get(),), fetch=True)
            if row:
                messagebox.showerror("Error", "This Employee ID is already assigned", parent=self.root)
            else:
                db_util.execute_query(
                    "INSERT INTO employee (eid, name, email, gender, contact, dob, doj, pass, utype, address, salary) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                    (
                        self.var_emp_id.get(), self.var_name.get(), self.var_email.get(),
                        self.var_gender.get(), self.var_contact.get(), self.var_dob.get(),
                        self.var_doj.get(), self.var_pass.get(), self.var_utype.get(),
                        self.txt_address.get('1.0', END).strip(), self.var_salary.get()
                    )
                )
                messagebox.showinfo("Success", "Employee Added Successfully", parent=self.root)
                self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def show(self):
        try:
            rows = db_util.execute_query("SELECT * FROM employee", fetch=True)
            self.employee_table.delete(*self.employee_table.get_children())
            for row in rows:
                self.employee_table.insert('', END, values=row)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def get_data(self, ev):
        f = self.employee_table.focus()
        content = (self.employee_table.item(f))
        row = content['values']
        if not row: return
        
        self.var_emp_id.set(row[0])
        self.var_name.set(row[1])
        self.var_email.set(row[2])
        self.var_gender.set(row[3])
        self.var_contact.set(row[4])
        self.var_dob.set(row[5])
        self.var_doj.set(row[6])
        self.var_pass.set(row[7])
        self.var_utype.set(row[8])
        self.txt_address.delete('1.0', END)
        self.txt_address.insert(END, row[9])
        self.var_salary.set(row[10])

    def update(self):
        if self.var_emp_id.get() == "":
            messagebox.showerror("Error", "Employee ID must be required", parent=self.root)
            return

        try:
            row = db_util.execute_query("SELECT * FROM employee WHERE eid=?", (self.var_emp_id.get(),), fetch=True)
            if not row:
                messagebox.showerror("Error", "Invalid Employee ID", parent=self.root)
            else:
                db_util.execute_query(
                    "UPDATE employee SET name=?, email=?, gender=?, contact=?, dob=?, doj=?, pass=?, utype=?, address=?, salary=? WHERE eid=?",
                    (
                        self.var_name.get(), self.var_email.get(), self.var_gender.get(),
                        self.var_contact.get(), self.var_dob.get(), self.var_doj.get(),
                        self.var_pass.get(), self.var_utype.get(), self.txt_address.get('1.0', END).strip(),
                        self.var_salary.get(), self.var_emp_id.get()
                    )
                )
                messagebox.showinfo("Success", "Employee Updated Successfully", parent=self.root)
                self.show()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def delete(self):
        if self.var_emp_id.get() == "":
            messagebox.showerror("Error", "Employee ID must be required", parent=self.root)
            return

        try:
            row = db_util.execute_query("SELECT * FROM employee WHERE eid=?", (self.var_emp_id.get(),), fetch=True)
            if not row:
                messagebox.showerror("Error", "Invalid Employee ID", parent=self.root)
            else:
                op = messagebox.askyesno("Confirm", "Do you really want to delete?", parent=self.root)
                if op:
                    db_util.execute_query("DELETE FROM employee WHERE eid=?", (self.var_emp_id.get(),))
                    messagebox.showinfo("Delete", "Employee Deleted Successfully", parent=self.root)
                    self.clear()
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

    def clear(self):
        self.var_emp_id.set("")
        self.var_name.set("")
        self.var_email.set("")
        self.var_gender.set("Select")
        self.var_contact.set("")
        self.var_dob.set("")
        self.var_doj.set("")
        self.var_pass.set("")
        self.var_utype.set("Admin")
        self.txt_address.delete('1.0', END)
        self.var_salary.set("")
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
            messagebox.showerror("Error", "Search input is required", parent=self.root)
            return

        try:
            # White-list columns to prevent SQL injection in column names
            valid_columns = {"Email": "email", "Name": "name", "Contact": "contact"}
            if search_by in valid_columns:
                db_column = valid_columns[search_by]
                # Parameterized query to prevent SQL injection in search values
                query = f"SELECT * FROM employee WHERE {db_column} LIKE ?"
                rows = db_util.execute_query(query, (f"%{search_txt}%",), fetch=True)

                if rows:
                    self.employee_table.delete(*self.employee_table.get_children())
                    for row in rows:
                        self.employee_table.insert('', END, values=row)
                else:
                    messagebox.showerror("Error", "No record found!!!", parent=self.root)
        except Exception as ex:
            messagebox.showerror("Error", f"Error due to : {str(ex)}")

if __name__ == "__main__":
    root = Tk()
    obj = EmployeeManager(root)
    root.mainloop()