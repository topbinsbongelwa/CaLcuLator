import tkinter as tk

# Button layout
button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "✓", "="]
]

# Colors
color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"

right_symbols = ["÷", "*", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

# Window setup
window = tk.Tk()
window.title("Calculator")
window.resizable(False, False)

frame = tk.Frame(window, bg=color_black)
frame.pack()

# Display
label = tk.Label(
    frame,
    text="0",
    font=("Arial", 45),
    bg=color_black,
    fg=color_white,
    anchor="e",
    width=14
)
label.grid(row=0, column=0, columnspan=4)

# Variables
current_input = "0"
operator = None
previous_value = None

# Remove .0 from whole numbers
def format_number(num):
    if num % 1 == 0:
        return str(int(num))
    return str(num)

# Button logic
def button_clicked(value):
    global current_input, operator, previous_value

    # Numbers
    if value in "0123456789":
        if current_input == "0":
            current_input = value
        else:
            current_input += value
        label.config(text=current_input)

    # Decimal
    elif value == ".":
        if "." not in current_input:
            current_input += "."
        label.config(text=current_input)

    # Operators
    elif value in ["+", "-", "*", "÷"]:
        if previous_value is None:
            previous_value = float(current_input)
        else:
            calculate()
        operator = value
        current_input = "0"

    # Equals
    elif value == "=":
        calculate()
        operator = None

    # Clear
    elif value == "AC":
        current_input = "0"
        operator = None
        previous_value = None
        label.config(text="0")

    # Negative toggle
    elif value == "+/-":
        if current_input != "0":
            if current_input.startswith("-"):
                current_input = current_input[1:]
            else:
                current_input = "-" + current_input
        label.config(text=current_input)

    # Percentage
    elif value == "%":
        current_input = str(float(current_input) / 100)
        label.config(text=current_input)

# Calculation logic
def calculate():
    global current_input, previous_value, operator

    if previous_value is not None and operator is not None:
        try:
            num1 = previous_value
            num2 = float(current_input)

            if operator == "+":
                result = num1 + num2
            elif operator == "-":
                result = num1 - num2
            elif operator == "*":
                result = num1 * num2
            elif operator == "÷":
                result = num1 * num2

            current_input = format_number(result)
            previous_value = result
            label.config(text=current_input)

        except:
            label.config(text="Error")
            current_input = "0"
            previous_value = None
            operator = None

# Create buttons
for row in range(len(button_values)):
    for col in range(len(button_values[0])):
        value = button_values[row][col]

        button = tk.Button(
            frame,
            text=value,
            font=("Arial", 20),
            width=5,
            height=2,
            command=lambda v=value: button_clicked(v)
        )

        if value in top_symbols:
            button.config(bg=color_light_gray, fg=color_black)
        elif value in right_symbols:
            button.config(bg=color_orange, fg=color_white)
        else:
            button.config(bg=color_dark_gray, fg=color_white)

        button.grid(row=row + 1, column=col, padx=1, pady=1)

# Center window
window.update()
w = window.winfo_width()
h = window.winfo_height()
sw = window.winfo_screenwidth()
sh = window.winfo_screenheight()

x = int((sw / 2) - (w / 2))
y = int((sh / 2) - (h / 2))

window.geometry(f"{w}x{h}+{x}+{y}")

window.mainloop()