
import tkinter as tk


def multiply():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        result = num1 * num2
        result_label.config(text="Product: " + str(result))
    except ValueError:
        result_label.config(text="Please enter valid numbers")


root = tk.Tk()
root.title("Multiplication Calculator")
root.geometry("350x300")
root.resizable(False, False)

title_label = tk.Label(
    root, text="Multiplication Calculator", font=("Arial", 16, "bold"))
title_label.pack(pady=15)

label1 = tk.Label(root, text="Enter First Number:")
label1.pack()

entry1 = tk.Entry(root, font=("Arial", 12))
entry1.pack(pady=5)

label2 = tk.Label(root, text="Enter Second Number:")
label2.pack()

entry2 = tk.Entry(root, font=("Arial", 12))
entry2.pack(pady=5)

multiply_button = tk.Button(root, text="Multiply",
                            command=multiply, font=("Arial", 12))
multiply_button.pack(pady=15)

result_label = tk.Label(root, text="Product: ", font=("Arial", 14, "bold"))
result_label.pack(pady=5)

root.mainloop()
