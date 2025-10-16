from tkinter import *
#set up the screen
screen=Tk()
screen.title("Introduction to Tkinter")
screen.geometry("400x400")
def add():
    try:
        num1=int(entry1.get())#textinput1
        num2=int(entry2.get())#textinput2
        #get the result
        result=num1+num2#display the result
        label_result.config(text=f"result:{result}",fg="green",)
    except ValueError:
        label_result.config(text="Please enter a valid number",fg="red")
#input fields and labels
Label(screen,text="First Number:").pack()
entry1=Entry(screen)
entry1.pack()
Label(screen,text="Second Number:").pack()
entry2=Entry(screen)
entry2.pack()
#button-add the numbers
Button(screen,text="Add",bg="blue",fg="white",command=add).pack(pady=10)
#result label
label_result=Label(screen,text="",font=("Arial",10))
label_result.pack()
#keep the window open
screen.mainloop()