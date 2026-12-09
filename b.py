from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Banking Application")
root.geometry("500x450")
root.configure(bg="light blue")

balance = 100000

Label1 = Label(
    root,
    text="Welcome to Banking application",
    bg="light blue",
    font=("Arial", 14, "bold")
)

Label1.pack(pady=20)

lbl1 = Label(root,text="Enter deposit amount:", bg="light blue")
lbl1.pack()

entry1 = Entry(root)
entry1.pack(pady=5)

lbl2 = Label(root,text="Enter withdrawal amount:", bg="light blue")
lbl2.pack()

entry2 = Entry(root)
entry2.pack(pady=5)

balance_label = Label(
    root,
    text="Current Balance: Rs. 10000",
    bg="light blue",
    font=("Arial", 12, "bold")
)
balance_label.pack(pady=20)


def deposit():
    global balance

    try:
        amount = int(entry1.get())

        if amount <= 0:
            messagebox.showerror("Error", "Enter a positive amount.")
            return

        balance += amount

        balance_label.config(
            text="Current Balance: Rs. " + str(balance)
        )

        entry1.delete(0, END)

        messagebox.showinfo("Success", "Amount deposited successfully!")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number.")


def withdraw():
    global balance

    try:
        amount = int(entry2.get())

        if amount <= 0:
            messagebox.showerror("Error", "Enter a positive amount.")

        elif amount > balance:
            messagebox.showerror("Error", "Insufficient balance!")

        else:
            balance -= amount

            balance_label.config(
                text="Current Balance: Rs. " + str(balance)
            )

            entry2.delete(0, END)

            messagebox.showinfo("Success", "Withdrawal successful!")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number.")


btn1 = Button(
    root,
    text="Deposit",
    command=deposit,
    bg="green",
    fg="white",
    width=15
)
btn1.pack(pady=5)

btn2 = Button(
    root,
    text="Withdraw",
    command=withdraw,
    bg="brown",
    fg="white",
    width=15
)
btn2.pack(pady=5)

root.mainloop()
