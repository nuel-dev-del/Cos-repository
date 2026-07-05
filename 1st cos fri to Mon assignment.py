import tkinter as tk

def on_click(button_text):
    current = entry.get()
    if button_text == "C":
        entry.delete(0, tk.END)
    elif button_text == "=":
        try:
            result = eval(current.replace('^', '**').replace('\\', '/'))
            entry.delete(0, tk.END)
            entry.insert(0, str(result))
        except:
            entry.delete(0, tk.END)
            entry.insert(0, "Error")
    elif button_text == "OFF":
        root.destroy()
    else:
        entry.insert(tk.END, button_text)

root = tk.Tk()
root.title("Mathematical Calculator")

entry = tk.Entry(root, width=20, font=('Arial', 18), borderwidth=5)
entry.grid(row=0, column=0, columnspan=4)

buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+',
    '^', '%', 'C', 'OFF'
]

row_val = 1
col_val = 0
for button in buttons:
    tk.Button(root, text=button, width=5, command=lambda b=button: on_click(b)).grid(row=row_val, column=col_val)
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

root.mainloop()