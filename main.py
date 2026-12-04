import sqlite3
from logging import warning
from datetime import datetime
import customtkinter as ctk
from tkinter import messagebox

from customtkinter import CTkLabel

connection = sqlite3.connect("expense_tracker.db")
cursor=connection.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS tracker(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    category TEXT,
    date TEXT,
    description TEXT
)
""")



cursor.execute("""CREATE TABLE IF NOT EXISTS income(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    amount REAL,
    source TEXT,
    date TEXT,
    description TEXT)
""")
#connection.commit()
#cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
#tables = cursor.fetchall()
#print(tables)

def add_expense(amount, category, date, description):
    cursor.execute(
        """INSERT INTO tracker (amount, category, date, description)
        VALUES (?, ?, ?, ?)""",
        (amount, category, date, description)
    )

    connection.commit()
    print("Expense added successfully!")





def add_income(amount, source, date, description):
    cursor.execute(
        """INSERT INTO income (amount, source, date, description)
        VALUES (?, ?, ?, ?)""",
        (amount, source, date, description)
    )

    connection.commit()
    print("income added successfully!")


#add_income(15000, "Salary", "2026-12-03", "December salary")
#cursor.execute("SELECT * FROM income")
#print(cursor.fetchall())

#add_expense(500, "Food", "2026-11-25", "Lunch")

#add_expense(1000, "clothes", "2026-11-25", "Baggy")

#add_expense(200, "film", "2026-11-25", "cinema")



def view_expenses():
    cursor.execute("SELECT * FROM tracker")
    expenses = cursor.fetchall()

    for expense in expenses:
        print("ID: ", expense[0])
        print("Amount: ", expense[1])
        print("Category: ", expense[2])
        print("Date: ", expense[3])
        print("Description: ", expense[4])
        print("--------------------")
view_expenses()


def total_expenses():

    cursor.execute("SELECT SUM(Amount) FROM tracker")
    amounts=cursor.fetchone()
    print("Total expenses: ", amounts[0])

total_expenses()



def total_income():
    cursor.execute("SELECT SUM(amount) FROM income")
    amountt=cursor.fetchone()
    print("Total income: ", amountt[0])

total_income()

ctk.set_appearance_mode("light")

app = ctk.CTk()

app.title("Personal Expense Tracker")
app.geometry("400x750")
#app.resizable(False, False)

main_frame = ctk.CTkScrollableFrame(app, fg_color="#FFFFFF")
main_frame.pack(fill="both", expand=True)


welcome = ctk.CTkLabel(
    main_frame,
    text="Hello, Arathi!",
    font=("Arial", 24, "bold"),
    text_color="#292929"
)
welcome.pack(pady=25, padx=20, anchor="w")



sub = ctk.CTkLabel(
    main_frame,
    text="Welcome to Your Expense Tracker",
    font=("Arial", 18),
    text_color="grey"
)
sub.pack(pady=5, padx=15, anchor="sw")


balance_card = ctk.CTkFrame(
    main_frame,
    fg_color="#8B1E2D",
    corner_radius=15,
    height=130
)

balance_card.pack(fill="x", padx=15, pady=20)


total_balance = ctk.CTkLabel(
    balance_card,
    text="TOTAL BALANCE ",
    font=("Arial", 12),
    text_color="white"
)
total_balance.pack(pady=5, padx=15, anchor="sw")



balance_amount = ctk.CTkLabel(
    balance_card,
    text="₹18,000",
    font=("Arial", 26,"bold"),
    text_color="white"
)
balance_amount.pack(pady=5, padx=15, anchor="w")



available_balance = ctk.CTkLabel(
    balance_card,
    text="Available Balance",
    font=("Arial", 11),
    text_color="white"
)
available_balance.pack(pady=5, padx=15, anchor="w")



summary_frame = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)
summary_frame.pack(fill="x", padx=15, pady=10)


income = ctk.CTkFrame(
    summary_frame,
    fg_color="#FCE8E8",
    corner_radius=15,
    width=155,
    height=120
)
income.pack(padx=5, pady=10,side="left")
#income.pack_propagate(False)


expense = ctk.CTkFrame(
    summary_frame,
    fg_color="#FCE8E8",
    corner_radius=15,
    width=155,
    height=120
)
expense.pack(padx=5, pady=10,side="right")
#expense.pack_propagate(False)


income_label = ctk.CTkLabel(
    income,
    text="TOTAL INCOME",
    font=("Arial", 12, "bold"),
    text_color="#292929"
)
income_label.pack(padx=12, anchor="w")


expense_label = ctk.CTkLabel(
    expense,
    text="TOTAL EXPENSES",
    font=("Arial", 12, "bold"),
    text_color="#292929"
)
expense_label.pack(padx=12, anchor="w")


income_amount = ctk.CTkLabel(
    income,
    text="₹30,000",
    font=("Arial", 20, "bold"),
    text_color="#292929"
)
income_amount.pack(padx=12, anchor="w")


expense_amount = ctk.CTkLabel(
    expense,
    text="₹20,000",
    font=("Arial", 20, "bold"),
    text_color="#292929"
)
expense_amount.pack(padx=12, anchor="w")


def update_total_income():
    cursor.execute("SELECT SUM(amount) FROM income")
    amountt = cursor.fetchone()
    total_inc = amountt[0] if amountt[0] is not None else 0
    income_amount.configure(text=f"₹{total_inc:,.2f}")
    return total_inc

def update_total_expense():
    cursor.execute("SELECT SUM(amount) FROM tracker")
    amounts = cursor.fetchone()
    total = amounts[0] if amounts[0] is not None else 0
    expense_amount.configure(text=f"₹{total:,.2f}")
    return total


def refresh_dashboard():
    income_total = update_total_income()
    expense_total = update_total_expense()

    balance = income_total - expense_total
    balance_amount.configure(text=f"₹{balance:,.2f}")

refresh_dashboard()

def refresh_transactions():
    for widget in recent_frame.winfo_children():
        widget.destroy()
    cursor.execute("SELECT * FROM tracker")
    expenses= cursor.fetchall()
    for record in expenses:
        create_transaction(record[0],record[1],record[2],record[3],record[4])






expense_breakdown_frame = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
)

expense_breakdown_frame.pack(fill="x", padx=15, pady=10)

breakdown_title=ctk.CTkLabel(
    expense_breakdown_frame,
    text="Expense Breakdown",
    font=("Arial", 12, "bold"),
    text_color="#292929"
)
breakdown_title.pack(padx=12, anchor="w")

category_list_frame = ctk.CTkFrame(
    expense_breakdown_frame,
    fg_color="transparent"
)
category_list_frame.pack(fill="x", padx=5, pady=5)


def category_expenses():
    cursor.execute("SELECT category,SUM(Amount) "
                   "FROM tracker "
                   "GROUP BY category")
    cate_expense=cursor.fetchall()
    #for category in cate_expense:
    #print(category[0], category[1])
    return cate_expense


def display_category_expenses(data):
    for widget in category_list_frame.winfo_children():
        widget.destroy()
    for category in data:
        category_label = ctk.CTkLabel(
            category_list_frame,
            text=category[0],
            font=("Arial", 12),
            text_color="#292929"
        )
        category_label.pack(padx=12, anchor="w")

        amount_label = ctk.CTkLabel(
            category_list_frame,
            text=f"₹{category[1]:.2f}",
            font=("Arial", 12, "bold"),
            text_color="#292929"
        )
        amount_label.pack(padx=12, anchor="w")


result = category_expenses()
display_category_expenses(result)









def open_add_expense_window():
    expense_window=ctk.CTkToplevel(app)
    expense_window.title("Add Expense")
    expense_window.resizable(width=False, height=False)
    expense_window.geometry("350x450")
    expense_window.lift()
    expense_window.focus_force()
    add_label=ctk.CTkLabel(
        expense_window,
        text="Add Expense",
        font=("Arial", 18, "bold"),
        text_color="#292929"
    )
    add_label.pack(padx=15, pady=15, anchor="n")

    amount_frame= ctk.CTkFrame(
        expense_window,
        fg_color="transparent"
    )
    amount_frame.pack(fill="x", padx=15, pady=10)

    cash_label=ctk.CTkLabel(
        amount_frame,
        text="Amount : ",
        font=("Arial", 12),
        text_color="#292929"

    )
    cash_label.pack(padx=5, pady=15, side="left")

    amount_entry=ctk.CTkEntry(master=amount_frame,placeholder_text="Enter Amount")
    amount_entry.pack(fill="x",padx=5, pady=15, side="left")


    category_frame= ctk.CTkFrame(
        expense_window,
        fg_color="transparent"
    )
    category_frame.pack(fill="x", padx=15, pady=10)

    category_label=ctk.CTkLabel(
        category_frame,
        text="Category : ",
        font=("Arial", 12),
        text_color="#292929"

    )
    category_label.pack(padx=5, pady=15, side="left")

    category_entry=ctk.CTkEntry(master=category_frame,placeholder_text="Enter category")
    category_entry.pack(padx=5, pady=10, side="left")


    date_frame= ctk.CTkFrame(
        expense_window,
        fg_color="transparent"
    )
    date_frame.pack(fill="x", padx=15, pady=10)

    date_label=ctk.CTkLabel(
        date_frame,
        text="Date : ",
        font=("Arial", 12),
        text_color="#292929"

    )
    date_label.pack(padx=5, pady=15, side="left")

    date_entry=ctk.CTkEntry(master=date_frame,placeholder_text="Enter date")
    date_entry.pack(padx=5, pady=10, side="left")


    description_frame= ctk.CTkFrame(
        expense_window,
        fg_color="transparent"
    )
    description_frame.pack(fill="x", padx=15, pady=10)

    description_label=ctk.CTkLabel(
        description_frame,
        text="Description : ",
        font=("Arial", 12),
        text_color="#292929"

    )
    description_label.pack(padx=5, pady=15, side="left")

    description_entry=ctk.CTkEntry(master=description_frame,placeholder_text="Enter description")
    description_entry.pack(padx=5, pady=10, side="left")


    def save():
        amount_value = amount_entry.get()
        category_value = category_entry.get()
        date_value = date_entry.get()
        description_value = description_entry.get()


        if len(amount_value.strip()) == 0:
            messagebox.showwarning("Warning", "Your amount column is empty..type your amount...", parent=expense_window)

        elif len(category_value.strip()) == 0:
            messagebox.showwarning("Warning", "Your category column is empty..type your category...", parent=expense_window)

        elif len(date_value.strip()) == 0:
            messagebox.showwarning("Warning", "Your date column is empty..type your date...", parent=expense_window)

        else:
            try:
                amount = float(amount_value)

            except ValueError:
                messagebox.showwarning("Warning", "Please enter a valid number.", parent=expense_window)

            else:
                if amount <= 0:
                    messagebox.showwarning("Warning", "Amount must be greater than zero.", parent=expense_window)

                else:
                    try:
                        datetime.strptime(date_value, "%d-%m-%Y")

                    except ValueError:
                        messagebox.showwarning("Warning", "Please enter a valid date in DD-MM-YYYY format.", parent=expense_window)

                    else:
                        add_expense(amount, category_value, date_value, description_value)
                        update_total_expense()
                        refresh_dashboard()
                        category_expenses()
                        refresh_transactions()
                        result = category_expenses()
                        display_category_expenses(result)
                        expense_window.destroy()



    button_save=ctk.CTkButton(master=expense_window,text="SAVE",fg_color="#8B1E2D",  text_color="#FFFFFF",command=save)
    button_save.pack(padx=5, pady=15)





#---------------------------------------------





def open_add_income_window():
    income_window=ctk.CTkToplevel(app)
    income_window.title("Add Income")
    income_window.resizable(width=False, height=False)
    income_window.geometry("350x450")
    add_label=ctk.CTkLabel(
        income_window,
        text="Add Income",
        font=("Arial", 18, "bold"),
        text_color="#292929"
    )
    add_label.pack(padx=15, pady=15, anchor="n")

    amount_frame= ctk.CTkFrame(
        income_window,
        fg_color="transparent"
    )
    amount_frame.pack(fill="x", padx=15, pady=10)

    cash_label=ctk.CTkLabel(
        amount_frame,
        text="Amount : ",
        font=("Arial", 12),
        text_color="#292929"

    )
    cash_label.pack(padx=5, pady=15, side="left")

    amount_entry=ctk.CTkEntry(master=amount_frame,placeholder_text="Enter Amount")
    amount_entry.pack(fill="x",padx=5, pady=15, side="left")


    source_frame= ctk.CTkFrame(
        income_window,
        fg_color="transparent"
    )
    source_frame.pack(fill="x", padx=15, pady=10)

    source_label=ctk.CTkLabel(
        source_frame,
        text="Source : ",
        font=("Arial", 12),
        text_color="#292929"

    )
    source_label.pack(padx=5, pady=15, side="left")

    source_entry=ctk.CTkEntry(master=source_frame,placeholder_text="Enter source")
    source_entry.pack(padx=5, pady=10, side="left")


    date_frame= ctk.CTkFrame(
        income_window,
        fg_color="transparent"
    )
    date_frame.pack(fill="x", padx=15, pady=10)

    date_label=ctk.CTkLabel(
        date_frame,
        text="Date : ",
        font=("Arial", 12),
        text_color="#292929"

    )
    date_label.pack(padx=5, pady=15, side="left")

    date_entry=ctk.CTkEntry(master=date_frame,placeholder_text="Enter date")
    date_entry.pack(padx=5, pady=10, side="left")


    description_frame= ctk.CTkFrame(
        income_window,
        fg_color="transparent"
    )
    description_frame.pack(fill="x", padx=15, pady=10)

    description_label=ctk.CTkLabel(
        description_frame,
        text="Description : ",
        font=("Arial", 12),
        text_color="#292929"

    )
    description_label.pack(padx=5, pady=15, side="left")

    description_entry=ctk.CTkEntry(master=description_frame,placeholder_text="Enter description")
    description_entry.pack(padx=5, pady=10, side="left")


    def save():
        amount_value = amount_entry.get()
        source_value = source_entry.get()
        date_value = date_entry.get()
        description_value = description_entry.get()

        if len(amount_value.strip()) == 0:
            messagebox.showwarning("Warning", "Your amount column is empty..type your amount...", parent=income_window)

        elif len(source_value.strip()) == 0:
            messagebox.showwarning("Warning", "Your source column is empty..type your category...", parent=income_window)

        elif len(date_value.strip()) == 0:
            messagebox.showwarning("Warning", "Your date column is empty..type your date...", parent=income_window)

        else:
            try:
                amount = float(amount_value)

            except ValueError:
                messagebox.showwarning("Warning", "Please enter a valid number.", parent=income_window)

            else:
                if amount <= 0:
                    messagebox.showwarning("Warning", "Amount must be greater than zero.", parent=income_window)

                else:
                    try:
                        datetime.strptime(date_value, "%d-%m-%Y")

                    except ValueError:
                        messagebox.showwarning("Warning", "Please enter a valid date in DD-MM-YYYY format.", parent=income_window)

                    else:
                        add_income(amount, source_value, date_value, description_value)
                        update_total_income()
                        #category_expenses()
                        #refresh_transactions()
                        #result = category_expenses()
                        #display_category_expenses(result)
                        income_window.destroy()
                        refresh_dashboard()


    button_save=ctk.CTkButton(master=income_window,text="SAVE",fg_color="#8B1E2D",  text_color="#FFFFFF",command=save)
    button_save.pack(padx=5, pady=15)

button_add_income=ctk.CTkButton(master=main_frame,text="Add income",fg_color="#8B1E2D",  text_color="#FFFFFF",command=open_add_income_window)
button_add_income.pack(padx=5, pady=15)






button_add=ctk.CTkButton(master=main_frame,text="+ Add Expense",fg_color="#8B1E2D",  text_color="#FFFFFF",command=open_add_expense_window)
button_add.pack(fill="x",pady=5,padx=15)


recent_title = ctk.CTkLabel(
    main_frame,
    text="Recent Transactions",
    font=("Arial", 18, "bold"),
    text_color="#292929"
)
recent_title.pack(padx=15, pady=15, anchor="w")

recent_frame=ctk.CTkScrollableFrame(main_frame,
                          fg_color="transparent"
                          )
recent_frame.pack(fill="both",expand=True, padx=15, pady=10)

def edit_expense(expense_id):
    cursor.execute("SELECT * FROM tracker WHERE id = ?", (expense_id,))
    record = cursor.fetchone()
    edit_window = ctk.CTkToplevel(app)
    edit_window.title("Edit")
    edit_window.resizable(width=False, height=False)
    edit_window.geometry("350x450")
    edit_window.lift()
    edit_window.focus_force()
    add_label=ctk.CTkLabel(
        edit_window,
        text="Edittt",
        font=("Arial", 18, "bold"),
        text_color="#292929"
    )
    add_label.pack(padx=15, pady=15, anchor="n")

    amount_frame= ctk.CTkFrame(
        edit_window,
        fg_color="transparent"
    )
    amount_frame.pack(fill="x", padx=15, pady=10)

    cash_label=ctk.CTkLabel(
        amount_frame,
        text="Amount : ",
        font=("Arial", 12),
        text_color="#292929"

    )
    cash_label.pack(padx=5, pady=15, side="left")

    amount_entry=ctk.CTkEntry(master=amount_frame,placeholder_text="Enter Amount")
    amount_entry.pack(fill="x",padx=5, pady=15, side="left")
    amount_entry.insert(0, record[1])


    category_frame= ctk.CTkFrame(
        edit_window,
        fg_color="transparent"
    )
    category_frame.pack(fill="x", padx=15, pady=10)

    category_label=ctk.CTkLabel(
        category_frame,
        text="Category : ",
        font=("Arial", 12),
        text_color="#292929"

    )
    category_label.pack(padx=5, pady=15, side="left")

    category_entry=ctk.CTkEntry(master=category_frame,placeholder_text="Enter category")
    category_entry.pack(padx=5, pady=10, side="left")
    category_entry.insert(0, record[2])



    date_frame= ctk.CTkFrame(
        edit_window,
        fg_color="transparent"
    )
    date_frame.pack(fill="x", padx=15, pady=10)

    date_label=ctk.CTkLabel(
        date_frame,
        text="Date : ",
        font=("Arial", 12),
        text_color="#292929"

    )
    date_label.pack(padx=5, pady=15, side="left")

    date_entry=ctk.CTkEntry(master=date_frame,placeholder_text="Enter date")
    date_entry.pack(padx=5, pady=10, side="left")
    date_entry.insert(0, record[3])


    description_frame= ctk.CTkFrame(
        edit_window,
        fg_color="transparent"
    )
    description_frame.pack(fill="x", padx=15, pady=10)

    description_label=ctk.CTkLabel(
        description_frame,
        text="Description : ",
        font=("Arial", 12),
        text_color="#292929"

    )
    description_label.pack(padx=5, pady=15, side="left")

    description_entry=ctk.CTkEntry(master=description_frame,placeholder_text="Enter description")
    description_entry.pack(padx=5, pady=10, side="left")
    description_entry.insert(0, record[4])
    def save_changes():
        amount_value=amount_entry.get()
        category_value=category_entry.get()
        date_value=date_entry.get()
        description_value=description_entry.get()

        if len(amount_value.strip()) == 0:
            messagebox.showwarning("Warning", "Your amount column is empty..type your amount...", parent=edit_window)

        elif len(category_value.strip()) == 0:
            messagebox.showwarning("Warning", "Your category column is empty..type your category...", parent=edit_window)

        elif len(date_value.strip()) == 0:
            messagebox.showwarning("Warning", "Your date column is empty..type your date...", parent=edit_window)

        else:
            try:
                amount = float(amount_value)

            except ValueError:
                messagebox.showwarning("Warning", "Please enter a valid number.", parent=edit_window)

            else:
                if amount <= 0:
                    messagebox.showwarning("Warning", "Amount must be greater than zero.", parent=edit_window)

                else:
                    try:
                        datetime.strptime(date_value, "%d-%m-%Y")

                    except ValueError:
                        messagebox.showwarning("Warning", "Please enter a valid date in DD-MM-YYYY format.", parent=edit_window)

                    else:
                        cursor.execute("""UPDATE tracker SET amount = ?, category = ?, date = ?, description = ? WHERE id = ?""",(amount, category_value, date_value, description_value, expense_id))
                        connection.commit()
                        update_total_expense()
                        refresh_transactions()
                        edit_window.destroy()
                        result = category_expenses()
                        display_category_expenses(result)
    savechanges_button = ctk.CTkButton(
    master=edit_window,
    text="SAVE CHANGES",
    fg_color="#8B1E2D",
    text_color="#FFFFFF",
    command=save_changes)
    savechanges_button.pack(padx=5, pady=15)


def delete_expense(expense_id):
    cursor.execute("DELETE FROM tracker WHERE id = ?", (expense_id,))
    connection.commit()
    update_total_expense()
    refresh_transactions()
    refresh_dashboard()

def create_transaction(id,amount,category,date,description):
    transaction_frame=ctk.CTkFrame(recent_frame,
                               fg_color="#FCE8E8",


                               )
    transaction_frame.pack(fill="x", padx=15, pady=5)

    details_frame = ctk.CTkFrame(
        transaction_frame,
        fg_color="transparent"
    )
    details_frame.pack(side="left", padx=10, pady=10)


    amount_frame = ctk.CTkFrame(
        transaction_frame,
        fg_color="transparent"
    )
    amount_frame.pack(side="right", padx=10, pady=5)

    category_label = ctk.CTkLabel(
        details_frame,
        text=category,
        font=("Arial", 14, "bold"),
        text_color="#292929"
    )
    category_label.pack(anchor="w", pady=1)


    description_label = ctk.CTkLabel(
        details_frame,
        text=description,
        font=("Arial", 12),
        text_color="grey"
    )
    description_label.pack(anchor="w", pady=1)

    date_label = ctk.CTkLabel(
        details_frame,
    text=date,
    font=("Arial", 11),
    text_color="grey"
    )
    date_label.pack(anchor="w", pady=1)



    amount_label = ctk.CTkLabel(
        amount_frame,
        text=amount,
        font=("Arial", 16, "bold"),
        text_color="#8B1E2D"
    )
    amount_label.pack(anchor="e", padx=5)

    delete_button= ctk.CTkButton(master=transaction_frame, text="Delete",width=35,
                                 height=35,fg_color="#8B1E2D",corner_radius=20,  text_color="#FFFFFF",command=lambda: delete_expense(id))
    delete_button.pack(padx=5, pady=15)

    edit_button=ctk.CTkButton(master=transaction_frame, text="Edit",width=35,height=35,fg_color="#8B1E2D",text_color="#FFFFFF",command=lambda: edit_expense(id))
    edit_button.pack(padx=5, pady=15)
    result = category_expenses()
    display_category_expenses(result)
#create_transaction(250,"fod","27 Nov 2026","Lunch")
#create_transaction(500,"shopping","26 Nov 2026","dress")
#create_transaction(120,"Travel","25 Nov 2026","Bus fare")


#def display_transactions():
    #cursor.execute("select * from tracker")
    #transactions=cursor.fetchall()
    #for transaction in transactions:
        #create_transaction(transaction[1],transaction[2],transaction[3],transaction[4])

#display_transactions()
refresh_transactions()


update_total_expense()
app.mainloop()