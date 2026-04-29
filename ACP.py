import tkinter as tk
from tkinter import messagebox

# Function to calculate interest
def calculate_interest():
    try:
        p = float(entry_principal.get())
        t = float(entry_time.get())
        r = float(entry_rate.get())

        # Simple Interest
        si = (p * t * r) / 100

        # Compound Interest
        ci = p * ((1 + r/100) ** t) - p

        # Display results
        result_si.config(text=f"Simple Interest: {si:.2f}")
        result_ci.config(text=f"Compound Interest: {ci:.2f}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers")

# Create window
root = tk.Tk()
root.title("Age Calculator App")
root.geometry("400x400")
root.configure(bg="#e6f2ff")

# Title Label
title_label = tk.Label(root, text="Interest Calculator", font=("Arial", 16, "bold"), bg="#e6f2ff")
title_label.pack(pady=10)

# Frame for inputs
frame = tk.Frame(root, bg="#e6f2ff")
frame.pack(pady=10)

# Principal
tk.Label(frame, text="Principal:", bg="#e6f2ff").grid(row=0, column=0, padx=5, pady=5)
entry_principal = tk.Entry(frame)
entry_principal.grid(row=0, column=1, padx=5, pady=5)

# Time
tk.Label(frame, text="Time (years):", bg="#e6f2ff").grid(row=1, column=0, padx=5, pady=5)
entry_time = tk.Entry(frame)
entry_time.grid(row=1, column=1, padx=5, pady=5)

# Rate
tk.Label(frame, text="Rate (%):", bg="#e6f2ff").grid(row=2, column=0, padx=5, pady=5)
entry_rate = tk.Entry(frame)
entry_rate.grid(row=2, column=1, padx=5, pady=5)

# Button
calc_button = tk.Button(root, text="Calculate", command=calculate_interest, bg="#4da6ff", fg="white")
calc_button.pack(pady=10)

# Results
result_si = tk.Label(root, text="Simple Interest: ", bg="#e6f2ff", font=("Arial", 12))
result_si.pack(pady=5)

result_ci = tk.Label(root, text="Compound Interest: ", bg="#e6f2ff", font=("Arial", 12))
result_ci.pack(pady=5)

# Run app
root.mainloop()