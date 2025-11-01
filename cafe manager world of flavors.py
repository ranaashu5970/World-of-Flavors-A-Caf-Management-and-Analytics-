import tkinter as tk
from tkinter import messagebox
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.pyplot as plt
import pandas as pd
import os

# File Setup
if not os.path.exists('users.csv'):
    pd.DataFrame(columns=['Name', 'Email', 'Password']).to_csv('users.csv', index=False)
if not os.path.exists('bills.csv'):
    pd.DataFrame(columns=['Name', 'Items', 'Total']).to_csv('bills.csv', index=False)

class CafeApp:
    def __init__(self, root):
        self.root = root
        self.root.title("World of Flavors")
        self.root.geometry("900x650")
        self.root.config(bg="#faf3e0")
        self.menu = {
            "Coffee": 50,
            "Tea": 30,
            "Burger": 100,
            "Pizza": 200,
            "Sandwich": 80
        }
        self.login_page()

    def login_page(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        tk.Label(self.root, text="World of Flavors", font=("Helvetica", 32, "bold italic"), fg="#8B4500", bg="#faf3e0").pack(pady=10)
        tk.Label(self.root, text="Welcome to World of Flavors", font=("Helvetica", 20, "italic"), fg="#4B3621", bg="#faf3e0").pack(pady=5)
        tk.Label(self.root, text="☕ Login or Sign up to continue ☕", bg="#faf3e0", fg="#444").pack(pady=10)
        tk.Label(self.root, text="Email:", bg="#faf3e0").pack()
        self.email_entry = tk.Entry(self.root, width=40)
        self.email_entry.pack()
        tk.Label(self.root, text="Password:", bg="#faf3e0").pack()
        self.pass_entry = tk.Entry(self.root, width=40, show="*")
        self.pass_entry.pack()
        tk.Button(self.root, text="Login", command=self.login_user, bg="#5a3d2b", fg="white", width=15).pack(pady=10)
        tk.Button(self.root, text="New User? Sign Up", command=self.signup_page, bg="#8b5e3c", fg="white", width=15).pack()

    def signup_page(self):
        for widget in self.root.winfo_children():
            widget.destroy()
        tk.Label(self.root, text="📝 Sign Up", font=("Helvetica", 20, "bold"), bg="#faf3e0", fg="#5a3d2b").pack(pady=20)
        tk.Label(self.root, text="Name:", bg="#faf3e0").pack()
        self.name_entry = tk.Entry(self.root, width=40)
        self.name_entry.pack()
        tk.Label(self.root, text="Email:", bg="#faf3e0").pack()
        self.signup_email = tk.Entry(self.root, width=40)
        self.signup_email.pack()
        tk.Label(self.root, text="Password:", bg="#faf3e0").pack()
        self.signup_pass = tk.Entry(self.root, width=40, show="*")
        self.signup_pass.pack()
        tk.Label(self.root, text="Confirm Password:", bg="#faf3e0").pack()
        self.signup_conf = tk.Entry(self.root, width=40, show="*")
        self.signup_conf.pack()
        tk.Button(self.root, text="Register", command=self.register_user, bg="#5a3d2b", fg="white", width=15).pack(pady=10)
        tk.Button(self.root, text="Back to Login", command=self.login_page, bg="#8b5e3c", fg="white", width=15).pack()

    def register_user(self):
        name = self.name_entry.get()
        email = self.signup_email.get()
        password = self.signup_pass.get()
        confirm = self.signup_conf.get()
        if not name or not email or not password:
            messagebox.showerror("Error", "All fields required!")
            return
        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match!")
            return
        df = pd.read_csv('users.csv')
        if email in df['Email'].values:
            messagebox.showerror("Error", "Email already registered!")
            return
        df.loc[len(df)] = [name, email, password]
        df.to_csv('users.csv', index=False)
        messagebox.showinfo("Success", "Registration successful! Please login.")
        self.login_page()

    def login_user(self):
        email = self.email_entry.get()
        password = self.pass_entry.get()
        df = pd.read_csv('users.csv')
        user = df[(df['Email'] == email) & (df['Password'] == password)]
        if not user.empty:
            messagebox.showinfo("Login Success", f"Welcome {user.iloc[0]['Name']}!")
            self.main_portal(user.iloc[0]['Name'])
        else:
            messagebox.showerror("Error", "Invalid email or password!")

    def main_portal(self, name):
        for widget in self.root.winfo_children():
            widget.destroy()
        tk.Label(self.root, text=f"☕ Welcome, {name}! ☕", font=("Helvetica", 22, "bold"), bg="#faf3e0", fg="#5a3d2b").pack(pady=20)
        tk.Button(self.root, text="Profile", command=lambda: self.show_profile(name), width=20, bg="#5a3d2b", fg="white").pack(pady=5)
        tk.Button(self.root, text="Menu & Billing", command=lambda: self.menu_page(name), width=20, bg="#5a3d2b", fg="white").pack(pady=5)
        tk.Button(self.root, text="Show Sales Analytics", command=self.show_sales_analytics, width=20, bg="#cc6600", fg="white").pack(pady=5)
        tk.Button(self.root, text="About Us", command=self.about_us, width=20, bg="#5a3d2b", fg="white").pack(pady=5)
        tk.Button(self.root, text="Logout", command=self.login_page, width=20, bg="#8b5e3c", fg="white").pack(pady=5)

    def show_profile(self, name):
        messagebox.showinfo("Profile", f"User: {name}\nThanks for visiting World of Flavors!")

    def menu_page(self, name):
        for widget in self.root.winfo_children():
            widget.destroy()
        tk.Label(self.root, text="🍽 Cafe Menu 🍽", font=("Helvetica", 20, "bold"), bg="#faf3e0", fg="#5a3d2b").pack(pady=20)
        self.quantity = {}
        for item, price in self.menu.items():
            frame = tk.Frame(self.root, bg="#faf3e0")
            frame.pack(pady=5)
            tk.Label(frame, text=f"{item} - ₹{price}", bg="#faf3e0", font=("Helvetica", 16)).pack(side="left", padx=10)
            self.quantity[item] = tk.Entry(frame, width=5, font=("Helvetica", 16))
            self.quantity[item].pack(side="right")
        btn_frame = tk.Frame(self.root, bg="#faf3e0")
        btn_frame.pack(pady=20)
        tk.Button(btn_frame, text="Generate Bill", command=lambda: self.generate_bill(name), bg="#5a3d2b", fg="white", font=("Helvetica", 16)).pack(side='left', padx=10)
        tk.Button(btn_frame, text="Back", command=lambda: self.main_portal(name), bg="#8b5e3c", fg="white", font=("Helvetica", 16)).pack(side='left', padx=10)

    def generate_bill(self, name):
        items, total = [], 0
        for item, price in self.menu.items():
            qty = self.quantity[item].get()
            if qty.isdigit() and int(qty) > 0:
                cost = int(qty) * price
                items.append(f"{item} x {qty} = ₹{cost}")
                total += cost
        if not items:
            messagebox.showwarning("Empty", "No items selected!")
            return
        df = pd.read_csv('bills.csv')
        df.loc[len(df)] = [name, ', '.join(items), total]
        df.to_csv('bills.csv', index=False)
        messagebox.showinfo("Bill Generated", f"Items:\n{chr(10).join(items)}\n\nTotal = ₹{total}")

    def show_sales_analytics(self):
        try:
            df = pd.read_csv('bills.csv')
            if df.empty:
                messagebox.showinfo("No Data", "No sales data available to show graphs")
                return
        except:
            messagebox.showinfo("No Data", "No sales data file found")
            return
        all_items = df['Items'].str.split(', ').explode()
        sales_dict = {}
        for entry in all_items.dropna():
            item_part = entry.split('=')[0].strip()
            item_name = item_part.split(' x ')[0]
            total_price = int(entry.split('=')[1].strip().replace("₹", ""))
            sales_dict[item_name] = sales_dict.get(item_name, 0) + total_price
        items = list(sales_dict.keys())
        totals = list(sales_dict.values())

        win = tk.Toplevel(self.root)
        win.title("Sales Analytics")

        fig1, ax1 = plt.subplots(figsize=(5,4))
        ax1.bar(items, totals, color='#5a3d2b')
        ax1.set_title("Total Sales by Item")
        ax1.set_ylabel("Sales (₹)")
        ax1.set_xlabel("Item")
        ax1.grid(axis='y', linestyle='--', alpha=0.7)
        canvas1 = FigureCanvasTkAgg(fig1, master=win)
        canvas1.draw()
        canvas1.get_tk_widget().pack(side=tk.LEFT, padx=20, pady=20)

        fig2, ax2 = plt.subplots(figsize=(5,4))
        ax2.pie(totals, labels=items, autopct='%1.1f%%', colors=plt.cm.Pastel1.colors)
        ax2.set_title("Sales Share by Item")
        canvas2 = FigureCanvasTkAgg(fig2, master=win)
        canvas2.draw()
        canvas2.get_tk_widget().pack(side=tk.RIGHT, padx=20, pady=20)

    def about_us(self):
        messagebox.showinfo("About Us", """
World of Flavors — where every cup tells a story and every sip delights. We are passionate about brewing quality coffee and serving delightful snacks in a cozy atmosphere.

Our mission is to create a warm community hub where everyone feels at home, blending tradition with modern flavors.

Thank you for being part of our journey. Experience coffee, the world of flavors
""")

if __name__ == "__main__":
    root = tk.Tk()
    app = CafeApp(root)
    root.mainloop()
