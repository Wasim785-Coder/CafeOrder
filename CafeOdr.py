import tkinter as tk
from tkinter import messagebox

menu = {
    'Pizza': 99,
    'Burger': 129,
    'Coffee': 80,
    'Pasta': 199,
    'Salad': 79,
}

discount_codes = {
    "PYTHON10": 10,
    "CAFE20": 20,
}

ordered_items = {}

def add_item():
    item = item_var.get()
    try:
        qty = int(qty_var.get())
        if qty <= 0:
            raise ValueError
    except ValueError:
        messagebox.showerror("Invalid Input", "Quantity must be a positive integer.")
        return

    if item in ordered_items:
        ordered_items[item] += qty
    else:
        ordered_items[item] = qty
    messagebox.showinfo("Item Added", f"{qty} x {item} added to order.")
    qty_var.set("")

def show_bill():
    if not ordered_items:
        messagebox.showwarning("No Items", "Please add some items to the order.")
        return

    total = 0
    bill_text = "\n--------- BILL ---------\n"
    bill_text += f"{'Item':10} {'Qty':>5} {'Price':>7} {'Subtotal':>10}\n"
    bill_text += "-" * 36 + "\n"

    for item, qty in ordered_items.items():
        price = menu[item]
        subtotal = price * qty
        total += subtotal
        bill_text += f"{item:10} {qty:>5} {price:>7} {subtotal:>10}\n"

    discount_code = discount_var.get().strip().upper()
    discount = discount_codes.get(discount_code, 0)
    bill_text += "-" * 36 + "\n"
    bill_text += f"{'Total':>26}: Rs{total}\n"

    if discount:
        discount_amt = total * discount / 100
        total -= discount_amt
        bill_text += f"{'Discount':>26}: -Rs{discount_amt:.2f}\n"

    bill_text += f"{'Final Amount':>26}: Rs{total:.2f}\n"
    bill_text += "----------------------------\nThank you for visiting Python Café!"

    messagebox.showinfo("Your Bill", bill_text)

def show_coupons():
    if not discount_codes:
        messagebox.showinfo("No Coupons", "There are currently no active discount coupons.")
        return

    msg = "🎁 Available Discount Coupons:\n\n"
    for code, percent in discount_codes.items():
        msg += f"{code}: {percent}% OFF\n"
    messagebox.showinfo("Available Coupons", msg)
# ================== GUI ====================
root = tk.Tk()
root.title("🧾 Python Café Order System")
root.geometry("400x450")
root.config(bg="#fef9f5")

tk.Label(root, text="☕ Welcome to Python Café ☕", font=("Arial", 16, "bold"), bg="#fef9f5").pack(pady=10)

item_var = tk.StringVar()
item_var.set("Pizza")
qty_var = tk.StringVar()
discount_var = tk.StringVar()

tk.Label(root, text="Select Item:", font=("Arial", 12), bg="#fef9f5").pack()
tk.OptionMenu(root, item_var, *menu.keys()).pack(pady=5)

tk.Label(root, text="Enter Quantity:", font=("Arial", 12), bg="#fef9f5").pack()
tk.Entry(root, textvariable=qty_var).pack(pady=5)

tk.Button(root, text="Add to Order", command=add_item, bg="lightgreen", width=20).pack(pady=10)

tk.Label(root, text="Discount Code (Optional):", font=("Arial", 12), bg="#fef9f5").pack()
tk.Button(root, text="Show Available Coupons", command=show_coupons, bg="#ffdb99", width=25).pack(pady=5)
tk.Entry(root, textvariable=discount_var).pack(pady=5)

tk.Button(root, text="Generate Bill", command=show_bill, bg="skyblue", width=20).pack(pady=20)

root.mainloop()
