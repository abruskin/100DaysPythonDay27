from tkinter import *

def button_clicked():
    print("clicked!")

    answer_label["text"] = int(input.get()) *1.609

window = Tk()
window.title("Mile to Km Converter")
window.config(padx=20, pady=20)

input=Entry(width=10)
input.grid(row=1, column=2)

miles_label=Label(text="miles")
miles_label.grid(row=1, column=3)

equals_label=Label(text="is equal to")
equals_label.grid(row=2, column=1)

answer_label=Label(text="0")
answer_label.grid(row=2, column=2)

km_label = Label(text="km")
km_label.grid(row=2, column=3)

button = Button(text="Calculate", command=button_clicked)
button.grid(row=3, column=2)






window.mainloop()

