from tkinter import *
import math

def button_press(num):
    global equation_text
    equation_text += str(num)
    equation_label.set(equation_text)

def clear_action():
    global equation_text
    equation_text = ""
    equation_label.set("")

def equals_action():
    global equation_text
    try:
        expression = equation_text.replace('^', '**')

        # Replace scientific functions with math module equivalents
        expression = expression.replace('sin', 'math.sin(math.radians')
        expression = expression.replace('cos', 'math.cos(math.radians')
        expression = expression.replace('tan', 'math.tan(math.radians')
        expression = expression.replace('log', 'math.log10')
        expression = expression.replace('ln', 'math.log')
        expression = expression.replace('√', 'math.sqrt')

        # Add closing parentheses for each opened function
        funcs = ['math.sin(math.radians', 'math.cos(math.radians', 'math.tan(math.radians', 'math.log10', 'math.log', 'math.sqrt']
        for func in funcs:
            count = expression.count(func)
            expression += ')' * count

        total = str(eval(expression))
        equation_label.set(total)
        equation_text = total
    except Exception:
        equation_label.set("Error")
        equation_text = ""

Window = Tk()
Window.title("Scientific Calculator")
Window.geometry("400x550")

equation_text = ""
equation_label = StringVar()

label = Label(Window, textvariable=equation_label, font=('consolas', 20), bg="white", width=24, height=2, anchor='e')
label.pack(pady=10)

frame = Frame(Window)
frame.pack()

# Original buttons in your exact positions:
button1 = Button(frame, text='1', height=4, width=9, font=35, command=lambda: button_press('1'))
button1.grid(row=0, column=0)

button2 = Button(frame, text='2', height=4, width=9, font=35, command=lambda: button_press('2'))
button2.grid(row=0, column=1)

button3 = Button(frame, text='3', height=4, width=9, font=35, command=lambda: button_press('3'))
button3.grid(row=0, column=2)

plus = Button(frame, text='+', height=4, width=9, font=35, command=lambda: button_press('+'))
plus.grid(row=0, column=3)

button4 = Button(frame, text='4', height=4, width=9, font=35, command=lambda: button_press('4'))
button4.grid(row=1, column=0)

button5 = Button(frame, text='5', height=4, width=9, font=35, command=lambda: button_press('5'))
button5.grid(row=1, column=1)

button6 = Button(frame, text='6', height=4, width=9, font=35, command=lambda: button_press('6'))
button6.grid(row=1, column=2)

minus = Button(frame, text='-', height=4, width=9, font=35, command=lambda: button_press('-'))
minus.grid(row=1, column=3)

button7 = Button(frame, text='7', height=4, width=9, font=35, command=lambda: button_press('7'))
button7.grid(row=2, column=0)

button8 = Button(frame, text='8', height=4, width=9, font=35, command=lambda: button_press('8'))
button8.grid(row=2, column=1)

button9 = Button(frame, text='9', height=4, width=9, font=35, command=lambda: button_press('9'))
button9.grid(row=2, column=2)

division = Button(frame, text='/', height=4, width=9, font=35, command=lambda: button_press('/'))
division.grid(row=2, column=3)

decimal = Button(frame, text='.', height=4, width=9, font=35, command=lambda: button_press('.'))
decimal.grid(row=3, column=0)

equals = Button(frame, text='=', height=4, width=9, font=35, command=equals_action)
equals.grid(row=3, column=1)

button0 = Button(frame, text='0', height=4, width=9, font=35, command=lambda: button_press('0'))
button0.grid(row=3, column=2)

multiplication = Button(frame, text='*', height=4, width=9, font=35, command=lambda: button_press('*'))
multiplication.grid(row=3, column=3)

# Scientific buttons below original grid

sci_frame = Frame(Window)
sci_frame.pack(pady=10)

sci_buttons = [
    ('sin', 0, 0), ('cos', 0, 1), ('tan', 0, 2), ('√', 0, 3),
    ('log', 1, 0), ('ln', 1, 1), ('(', 1, 2), (')', 1, 3),
    ('^', 2, 0),
]

for (text, row, col) in sci_buttons:
    sci_button = Button(sci_frame, text=text, height=3, width=9, font=20,
                        command=lambda t=text: button_press(t if t != '√' else '√'))
    sci_button.grid(row=row, column=col, padx=3, pady=3)

# Clear button at bottom
clear_button = Button(Window, text='Clear', height=2, width=38, font=20, command=clear_action)
clear_button.pack(pady=10)

Window.mainloop()
