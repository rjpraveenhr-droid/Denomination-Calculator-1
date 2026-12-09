
from tkinter import *
from tkinter import messagebox

root = Tk()
root.title("Reading Schedule Planner")
root.geometry("600x400")
root.configure(bg="light blue")


def topwin():
    top = Toplevel(root)
    top.title("Reading Calculator")
    top.geometry("500x400")
    top.configure(bg="light grey")

    label1 = Label(
        top,
        text="Enter total number of pages in the book:",
        bg="light grey"
    )
    label1.place(x=100, y=50)

    entry1 = Entry(top)
    entry1.place(x=180, y=80)

    label2 = Label(
        top,
        text="Enter number of pages to read each day:",
        bg="light grey"
    )
    label2.place(x=100, y=130)

    entry2 = Entry(top)
    entry2.place(x=180, y=160)

    lbl = Label(
        top,
        text="Your Reading Schedule",
        bg="light grey"
    )
    lbl.place(x=180, y=220)

    l1 = Label(top, text="Complete reading days:", bg="light grey")
    l1.place(x=100, y=260)

    l2 = Label(top, text="Remaining pages:", bg="light grey")
    l2.place(x=100, y=300)

    t1 = Entry(top)
    t1.place(x=280, y=260)

    t2 = Entry(top)
    t2.place(x=280, y=300)

    def calculator():
        try:
            total_pages = int(entry1.get())
            daily_pages = int(entry2.get())

            if total_pages <= 0 or daily_pages <= 0:
                messagebox.showerror(
                    "Error",
                    "Please enter positive numbers."
                )
                return

            days = total_pages // daily_pages
            remaining = total_pages % daily_pages

            t1.delete(0, END)
            t2.delete(0, END)

            t1.insert(END, str(days))
            t2.insert(END, str(remaining))

        except ValueError:
            messagebox.showerror(
                "Error",
                "Please enter valid numbers."
            )

    btn = Button(
        top,
        text="Calculate",
        command=calculator,
        bg="brown",
        fg="white"
    )
    btn.place(x=220, y=190)


label = Label(
    root,
    text="Welcome to Reading Schedule Planner!",
    bg="light blue",
    font=("Arial", 14)
)
label.place(relx=0.5, y=120, anchor=CENTER)


button = Button(
    root,
    text="Let's Get Started!",
    command=topwin,
    bg="brown",
    fg="white"
)
button.place(relx=0.5, y=200, anchor=CENTER)

root.mainloop()
