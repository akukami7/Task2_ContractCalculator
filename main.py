import tkinter as tk

root = tk.Tk()
root.title("Задача 2 — Калькулятор договора")

labels = ["Цена", "Количество", "НДС %"]
vars_ = [tk.StringVar(), tk.StringVar(), tk.StringVar()]
for i, lab in enumerate(labels):
    tk.Label(root, text=lab + ":").grid(row=i, column=0, sticky="w", padx=8, pady=4)
    tk.Entry(root, textvariable=vars_[i], width=20).grid(row=i, column=1, padx=8, pady=4)

out_var = tk.StringVar(value="Итого: —")
def calc():
    try: p = float(vars_[0].get() or 0)
    except: p = 0.0
    try: q = int(float(vars_[1].get() or 0))
    except: q = 0
    try: v = float(vars_[2].get() or 0)
    except: v = 0.0
    subtotal = p * q
    total = subtotal * (1 + v/100.0)
    out_var.set(f"Итого: {total:.2f}")

tk.Button(root, text="Рассчитать", command=calc).grid(row=3, column=0, columnspan=2, pady=8)
tk.Label(root, textvariable=out_var, font=("Segoe UI", 12, "bold")).grid(row=4, column=0, columnspan=2, pady=8)

root.mainloop()
