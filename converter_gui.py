import tkinter as tk
from tkinter import ttk, messagebox

# Conversion rates to meters
unit_meter = {
    "mm": 0.001,
    "cm": 0.01,
    "m": 1,
    "km": 1000,
    "in": 0.0254,
    "ft": 0.3048,
    "yd": 0.9144,
    "mi": 1609.34
}

def convert_length():
    try:
        value = float(entry_value.get())
        from_unit = from_unit_var.get()
        to_unit = to_unit_var.get()

        value_in_meters = value * unit_meter[from_unit]
        result = value_in_meters / unit_meter[to_unit]

        result_label.config(
            text=f"{value} {from_unit} = {result:.4f} {to_unit}"
        )

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")

# Create main window
window = tk.Tk()
window.title("Length Unit Converter")
window.geometry("350x300")
window.resizable(False, False)

# Title
title_label = tk.Label(
    window,
    text="Length Unit Converter",
    font=("Arial", 14, "bold")
)
title_label.pack(pady=10)

# Value entry
tk.Label(window, text="Enter value:").pack()
entry_value = tk.Entry(window)
entry_value.pack()

# From unit
tk.Label(window, text="Convert from:").pack(pady=(10, 0))
from_unit_var = tk.StringVar(value="m")
from_unit_menu = ttk.Combobox(
    window,
    textvariable=from_unit_var,
    values=list(unit_meter.keys()),
    state="readonly"
)
from_unit_menu.pack()

# To unit
tk.Label(window, text="Convert to:").pack(pady=(10, 0))
to_unit_var = tk.StringVar(value="cm")
to_unit_menu = ttk.Combobox(
    window,
    textvariable=to_unit_var,
    values=list(unit_meter.keys()),
    state="readonly"
)
to_unit_menu.pack()

# Convert button
convert_button = tk.Button(
    window,
    text="Convert",
    command=convert_length
)
convert_button.pack(pady=15)

# Result label
result_label = tk.Label(
    window,
    text="Result will appear here",
    font=("Arial", 10, "bold")
)
result_label.pack()

# Run the app
window.mainloop()
