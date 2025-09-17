import tkinter as tk
from tkinter import ttk

# Create the main window
root = tk.Tk()
root.title('Attractive Themed Calculator')
root.geometry('320x480')
root.config(bg='light blue')  # Light back ground
# Style configuration for buttons
style = ttk.Style(root)
style.configure('TButton', font=('Helvetica', 35), padding=15, relief='flat', background='red', foreground='Blue')
style.map('TButton', background=[('active', 'cyan')], foreground=[('active', 'RED')])

# Entry widget for display
entry = ttk.Entry(root, font=('Helvetica', 35), justify='right')
entry.grid(row=0, column=0, columnspan=4, pady=20, padx=10, sticky='we')
entry.focus()

# Variable to hold current value in display
current_value = tk.StringVar(value='')
entry.config(textvariable=current_value)

# Button click event handler
def on_button_click(symbol):
    if symbol == 'C':
        current_value.set('')
    elif symbol == '=':
        try:
            result = str(eval(current_value.get()))
            current_value.set(result)
        except Exception:
            current_value.set('Error')
    else:
        current_value.set(current_value.get() + symbol)

# Buttons layout
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    'C', '0', '=', '+'
]

for i, symbol in enumerate(buttons):
    row = (i // 4) + 1
    col = i % 4
    b = ttk.Button(root, text=symbol, command=lambda s=symbol: on_button_click(s))
    b.grid(row=row, column=col, sticky='nsew', padx=3, pady=5)

# Configure grid to make buttons expand evenly
for i in range(5):
    root.grid_rowconfigure(i, weight=1)
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

root.mainloop()

