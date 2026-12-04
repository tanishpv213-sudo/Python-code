
import tkinter as tk
from tkinter import ttk

root = tk.Tk()
root.title("Length Converter App")
root.geometry("400x400")
root.configure(bg="#E8F0FE")
root.resizable(False, False)

title = tk.Label(
    root,
    text="Length Converter",
    font=("Arial", 20, "bold"),
    bg="#E8F0FE",
    fg="#1A237E"
)
title.pack(pady=20)

tk.Label(
    root,
    text="Enter Length:",
    font=("Arial", 12, "bold"),
    bg="#E8F0FE",
    fg="#1565C0"
).pack(pady=5)

entry = tk.Entry(
    root,
    font=("Arial", 14),
    justify="center",
    bg="#FFFFFF",
    fg="#D32F2F",
    width=20
)
entry.pack(pady=10)

tk.Label(
    root,
    text="Convert To:",
    font=("Arial", 12, "bold"),
    bg="#E8F0FE",
    fg="#1565C0"
).pack(pady=5)

unit = ttk.Combobox(
    root,
    values=["Kilometers", "Meters", "Centimeters", "Millimeters"],
    font=("Arial", 11),
    state="readonly"
)
unit.current(1)
unit.pack(pady=10)

result = tk.Label(
    root,
    text="Result: 0",
    font=("Arial", 16, "bold"),
    bg="#E8F0FE",
    fg="#2E7D32"
)
result.pack(pady=20)


def convert():
    try:
        value = float(entry.get())
        selected = unit.get()

        if selected == "Kilometers":
            answer = value / 1000
        elif selected == "Meters":
            answer = value
        elif selected == "Centimeters":
            answer = value * 100
        else:
            answer = value * 1000

        result.config(text=f"Result: {answer:g}", fg="#2E7D32")

    except ValueError:
        result.config(text="Enter a valid number!", fg="#D32F2F")


button = tk.Button(
    root,
    text="Convert",
    font=("Arial", 12, "bold"),
    bg="#1565C0",
    fg="white",
    activebackground="#0D47A1",
    activeforeground="white",
    command=convert,
    width=15
)
button.pack(pady=10)

root.mainloop()
