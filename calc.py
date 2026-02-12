'''
import tkinter as tk
class Calculator:
    def __init__(self,root):
        self.root=root
        self.root.title("CALCULATOR")
        self.root.geometry("300x300")
        self.expression=""
        self.input_text=tk.StringVar() #stringvar is used for mutable
        self.create_display()
        self.create_Buttons()

    def create_display(self):
        frame=tk.Frame()    
        frame.pack() #pack is used to show for visibility purpose

        entry=tk.Entry(frame,textvariable=self.input_text,font=("Arial",18),justify="right") #entry is used to create entry label
        entry.pack()
    
    def create_Buttons(self):
        frame=tk.Frame()
        frame.pack()

        buttons=[('7',1,0),('8',1,1),('9',1,2),('/',1,3),
                 ('4',2,0),('5',2,1),('6',2,2),('*',2,3),
                 ('1',3,0),('2',3,1),('3',3,2),('-',3,3),
                 ('0',4,0),('.',4,1),('=',4,2),('+',4,3),]
        for text,row,col in buttons:
            if text=='=':
                btn=tk.Button(frame,text=text,width=6,height=2,bg="yellow",command=self.calculator) #cammand calls the another function
            else:
                btn=tk.Button(frame,text=text,width=6,height=2,bg="lightgreen",command=lambda t=text:self.press(t))
            btn.grid(row=row,column=col)
        tk.Button(frame,text="C",width=26,height=2,bg="pink",command=self.clear).grid(row=5,column=0,columnspan=4)
    def press(self,value):
        self.expression+=(value)
        self.input_text.set(self.expression)
    
    def calculator(self):
        try:
            result=str(eval(self.expression)) #it converts the string part into integer part like "7+5" to 7+5 and give the result as 12
            self.expression=result
            self.input_text.set(result)
        except:
            self.input_text.set('Error')
            self.expression=""
    def clear(self):
        self.input_text.set("")
        self.expression=""


root=tk.Tk()
Calculator(root)
root.mainloop()
'''
import tkinter as tk
import math

# ---------------- BASIC CALCULATOR ----------------
class BasicCalculator:
    def __init__(self, root):
        self.root = root
        self.frame = tk.Frame(root)
        self.expression = ""
        self.input_text = tk.StringVar()

        self.create_display()
        self.create_buttons()

    def create_display(self):
        entry = tk.Entry(self.frame, textvariable=self.input_text,
                         font=("Arial", 18), justify="right")
        entry.grid(row=0, column=0, columnspan=4, pady=5)

    def create_buttons(self):
        buttons = [
            ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
            ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
            ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
            ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3)
        ]

        for text, r, c in buttons:
            if text == '=':
                tk.Button(self.frame, text=text, width=6, height=2,
                          command=self.calculate).grid(row=r, column=c)
            else:
                tk.Button(self.frame, text=text, width=6, height=2,
                          command=lambda t=text: self.press(t)).grid(row=r, column=c)

        tk.Button(self.frame, text="C", width=26, height=2,
                  command=self.clear).grid(row=5, column=0, columnspan=4)

    def press(self, value):
        self.expression += value
        self.input_text.set(self.expression)

    def calculate(self):
        try:
            result = str(eval(self.expression))
            self.expression = result
            self.input_text.set(result)
        except:
            self.input_text.set("Error")
            self.expression = ""

    def clear(self):
        self.expression = ""
        self.input_text.set("")

    def show(self):
        self.frame.pack()

    def hide(self):
        self.frame.pack_forget()


# ---------------- SCIENTIFIC CALCULATOR ----------------
class ScientificCalculator:
    def __init__(self, root):
        self.root = root
        self.frame = tk.Frame(root)
        self.expression = ""
        self.input_text = tk.StringVar()

        self.create_display()
        self.create_buttons()

    def create_display(self):
        entry = tk.Entry(self.frame, textvariable=self.input_text,
                         font=("Arial", 18), justify="right", width=25)
        entry.grid(row=0, column=0, columnspan=5, pady=5)

    def create_buttons(self):
        buttons = [
            ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3), ('sin',1,4),
            ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3), ('cos',2,4),
            ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3), ('tan',3,4),
            ('0',4,0), ('.',4,1), ('(',4,2), (')',4,3), ('+',4,4),
            ('π',5,0), ('√',5,1), ('x²',5,2), ('log',5,3), ('=',5,4)
        ]

        for text, r, c in buttons:
            if text == '=':
                tk.Button(self.frame, text=text, width=6, height=2,
                          command=self.calculate).grid(row=r, column=c)
            else:
                tk.Button(self.frame, text=text, width=6, height=2,
                          command=lambda t=text: self.press(t)).grid(row=r, column=c)

        tk.Button(self.frame, text="C", width=34, height=2,
                  command=self.clear).grid(row=6, column=0, columnspan=5)

    def press(self, value):
        if value == 'π':
            self.expression += str(math.pi)
        elif value == '√':
            self.expression += "math.sqrt("
        elif value == 'x²':
            self.expression += "**2"
        elif value == 'sin':
            self.expression += "math.sin("
        elif value == 'cos':
            self.expression += "math.cos("
        elif value == 'tan':
            self.expression += "math.tan("
        elif value == 'log':
            self.expression += "math.log10("
        else:
            self.expression += value

        self.input_text.set(self.expression)

    def calculate(self):
        try:
            # Auto-close missing brackets
            open_brackets = self.expression.count('(')
            close_brackets = self.expression.count(')')
            self.expression += ')' * (open_brackets - close_brackets)

            result = str(eval(self.expression))
            self.expression = result
            self.input_text.set(result)
        except:
            self.input_text.set("Error")
            self.expression = ""

    def clear(self):
        self.expression = ""
        self.input_text.set("")

    def show(self):
        self.frame.pack()

    def hide(self):
        self.frame.pack_forget()


# ---------------- MAIN APPLICATION ----------------
root = tk.Tk()
root.title("Calculator")
root.geometry("350x420")

basic = BasicCalculator(root)
scientific = ScientificCalculator(root)

# Mode buttons
menu = tk.Frame(root)
menu.pack()

tk.Button(menu, text="Basic", command=lambda: (scientific.hide(), basic.show())).pack(side="left")
tk.Button(menu, text="Scientific", command=lambda: (basic.hide(), scientific.show())).pack(side="left")

basic.show()  # default view

root.mainloop()
