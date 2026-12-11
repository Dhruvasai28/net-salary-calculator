from tkinter import *
from tkinter import messagebox
from salary import Salary

page = Tk()
page.title("Net Salary")
page.geometry("600x500")

obj = Salary()


def netsalary():
    try:
        name = txt5.get().strip()

        if name == "":
            messagebox.showerror("Error", "Enter employee name")
            return

        basic = float(txt1.get())
        hra = float(txt2.get())
        da = float(txt3.get())
        tax = float(txt4.get())

        if basic < 0 or hra < 0 or da < 0:
            messagebox.showerror(
                "Error", "Salary cannot be negative")
            return

        if tax < 0 or tax > 100:
            messagebox.showerror(
                "Error", "Tax must be between 0 and 100")
            return

        net_sal = obj.calculate(basic, hra, da, tax)

        messagebox.showinfo(
            "Result", f"Employee: {name}\nNet Salary: {net_sal:.2f}"
        
        )

    except ValueError:
        messagebox.showerror(
            "Error", "Enter valid numeric values")


# Text boxes
txt1 = Entry(page, font=("Arial", 12))
txt1.place(x=150, y=30)

txt2 = Entry(page, font=("Arial", 12))
txt2.place(x=150, y=70)

txt3 = Entry(page, font=("Arial", 12))
txt3.place(x=150, y=110)

txt4 = Entry(page, font=("Arial", 12))
txt4.place(x=150, y=150)

txt5 = Entry(page, font=("Arial", 12))
txt5.place(x=150, y=190)

# Labels
Label(page, text="Basic:", font=("Arial", 12)).place(x=20, y=30)
Label(page, text="HRA:", font=("Arial", 12)).place(x=20, y=70)
Label(page, text="DA:", font=("Arial", 12)).place(x=20, y=110)
Label(page, text="Tax (%):", font=("Arial", 12)).place(x=20, y=150)
Label(page, text="Name:", font=("Arial", 12)).place(x=20, y=190)

# Button
Button(
    page,
    text="NET SAL",
    font=("Arial", 12),
    command=netsalary
).place(x=150, y=230)

page.mainloop()