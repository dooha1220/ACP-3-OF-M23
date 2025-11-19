import tkinter as tk
from tkinter import ttk

# --- Conversion values (in meters) ---
units = {
    "Meters (m)": 1,
    "Kilometers (km)": 1000,
    "Centimeters (cm)": 0.01,
    "Millimeters (mm)": 0.001,
    "Miles (mi)": 1609.34,
    "Yards (yd)": 0.9144,
    "Feet (ft)": 0.3048,
    "Inches (in)": 0.0254
}

# --- Main Window ---
root = tk.Tk()
root.title("Length Converter")
root.geometry("400x300")
root.config(bg="#f0f4f7")

# --- Title ---
title = tk.Label(root, text="Length Converter", font=("Arial", 18, "bold"), bg="#f0f4f7")
title.pack(pady=10)

# --- Input Frame ---
frame = tk.Frame(root, bg="#f0f4f7")
frame.pack(pady=10)

# Input Entry
input_value = tk.Entry(frame, font=("Arial", 14), width=10, justify="center")
input_value.grid(row=0, column=0, padx=10)

# From Unit Dropdown
from_unit = ttk.Combobox(frame, values=list(units.keys()), width=15, state="readonly")
from_unit.current(0)
from_unit.grid(row=0, column=1, padx=10)

# To Unit Dropdown
to_unit = ttk.Combobox(frame, values=list(units.keys()), width=15, state="readonly")
to_unit.current(1)
to_unit.grid(row=1, column=1, padx=10, pady=10)

# --- Output Label ---
result_label = tk.Label(root, text="Result: ", font=("Arial", 16), bg="#f0f4f7")
result_label.pack(pady=20)

# --- Conversion Function ---
def convert():
    try:
        value = float(input_value.get())
        from_factor = units[from_unit.get()]
        to_factor = units[to_unit.get()]

        # Convert to meters → convert to target unit
        result = (value * from_factor) / to_factor
        result_label.config(text=f"Result: {result:.4f}")
    except ValueError:
        result_label.config(text="Result: Invalid Input")

# --- Convert Button ---
convert_btn = tk.Button(root, text="Convert", font=("Arial", 14), bg="#4a90e2", fg="white",
                        width=12, command=convert)
convert_btn.pack(pady=10)

root.mainloop()
