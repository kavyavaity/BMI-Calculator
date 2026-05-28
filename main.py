import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import matplotlib.pyplot as plt

# Store BMI history
bmi_history = []

# BMI Calculation Function
def calculate_bmi():
    try:
        weight = float(weight_entry.get())
        height = float(height_entry.get())

        bmi = weight / (height ** 2)
        bmi = round(bmi, 2)

        bmi_history.append(bmi)

        # BMI Categories
        if bmi < 18.5:
            category = "Underweight"
            color = "orange"
            suggestion = "You should eat a nutritious balanced diet."

        elif 18.5 <= bmi < 24.9:
            category = "Normal Weight"
            color = "green"
            suggestion = "Great! Maintain your healthy lifestyle."

        elif 25 <= bmi < 29.9:
            category = "Overweight"
            color = "dark orange"
            suggestion = "Regular exercise and healthy eating recommended."

        else:
            category = "Obese"
            color = "red"
            suggestion = "Consult a healthcare expert for proper guidance."

        result_label.config(
            text=f"BMI: {bmi}\nCategory: {category}\n\n{suggestion}",
            fg=color
        )

    except:
        messagebox.showerror("Error", "Please enter valid numbers")


# Reset Function
def reset_fields():
    weight_entry.delete(0, tk.END)
    height_entry.delete(0, tk.END)
    result_label.config(text="")


# Show BMI Graph
def show_graph():

    if len(bmi_history) == 0:
        messagebox.showinfo("No Data", "No BMI history available")
        return

    plt.figure(figsize=(6, 4))
    plt.plot(bmi_history, marker='o')
    plt.title("BMI History")
    plt.xlabel("Attempt")
    plt.ylabel("BMI")
    plt.grid(True)
    plt.show()


# Main Window
root = tk.Tk()
root.title("Advanced BMI Calculator")
root.geometry("500x600")
root.config(bg="#1e1e1e")

# Title
title = tk.Label(
    root,
    text="BMI Calculator",
    font=("Helvetica", 24, "bold"),
    bg="#1e1e1e",
    fg="white"
)

title.pack(pady=20)

# Weight Label
weight_label = tk.Label(
    root,
    text="Enter Weight (kg)",
    font=("Helvetica", 14),
    bg="#1e1e1e",
    fg="white"
)

weight_label.pack(pady=10)

# Weight Entry
weight_entry = ttk.Entry(root, font=("Helvetica", 14))
weight_entry.pack(pady=10)

# Height Label
height_label = tk.Label(
    root,
    text="Enter Height (m)",
    font=("Helvetica", 14),
    bg="#1e1e1e",
    fg="white"
)

height_label.pack(pady=10)

# Height Entry
height_entry = ttk.Entry(root, font=("Helvetica", 14))
height_entry.pack(pady=10)

# Calculate Button
calculate_button = tk.Button(
    root,
    text="Calculate BMI",
    font=("Helvetica", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=10,
    pady=5,
    command=calculate_bmi
)

calculate_button.pack(pady=20)

# Reset Button
reset_button = tk.Button(
    root,
    text="Reset",
    font=("Helvetica", 12, "bold"),
    bg="#f44336",
    fg="white",
    padx=10,
    pady=5,
    command=reset_fields
)

reset_button.pack(pady=10)

# Graph Button
graph_button = tk.Button(
    root,
    text="Show BMI Graph",
    font=("Helvetica", 12, "bold"),
    bg="#2196F3",
    fg="white",
    padx=10,
    pady=5,
    command=show_graph
)

graph_button.pack(pady=10)

# Result Label
result_label = tk.Label(
    root,
    text="",
    font=("Helvetica", 16, "bold"),
    bg="#1e1e1e",
    fg="white",
    justify="center"
)

result_label.pack(pady=30)

# Run App
root.mainloop()