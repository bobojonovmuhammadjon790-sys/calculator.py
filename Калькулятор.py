import tkinter as tk

def calculator():
    try:
        expression = entry.get()
        result = eval(expression)
        label_result.config(text=f"Результат: {result}", fg="green")
    except:
        label_result.config(text="Ошибка в выражении!", fg="red")

root = tk.Tk()
root.title("Калькулятор")
root.geometry("500x400")
root.resizable(False, False)

label = tk.Label(
    root,
    text="Введите выражение",
    font=("Arial", 12, "bold"),
    fg="blue"
)
label.pack(pady=20)

entry = tk.Entry(
    root,
    font=("Arial", 15),
    width=20,
    justify="center"
)
entry.pack(pady=10)

button = tk.Button(
    root,
    text="Посчитать",
    bg="green",
    fg="white",
    font=("Arial", 12),
    command=calculator
)
button.pack(pady=15)

label_result = tk.Label(
    root,
    text="Результат:",
    font=("Arial", 15, "bold")
)
label_result.pack(pady=20)

root.mainloop()
