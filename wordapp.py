import tkinter as tk
import tkinter.messagebox
import random
# Downloading the necessary libraries.

RELX = 0.1
GAP = 0.015
RELY = 0.1
RELHEI = 0.12
RELWE = 0.3
fn = (' ', 12)
# Necessary variables.


def get_word():

    word = list(EN1.get())

    if ' ' in word:  #-> Remove spaces from letters.
        space = ' '
        word.insert(len(word), ' ')
        for space in word:
            word.remove(' ')

    try:  # -> Verify number entry.
        num = int(EN2.get())
    except ValueError:
        tkinter.messagebox.showerror('Error', 'You did not enter a number or letters.')

    try:  # -> Checking that the values are entered correctly.
        n = 0
        if num <= 0:
            tkinter.messagebox.showerror('Error', 'The number is less than zero.')
        elif len(word) < num:
            tkinter.messagebox.showerror('Error', 'The number is greater than the number of letters.')
        else:
            while n <= 15:  # -> Message box loop to find word.
                gen = random.sample(word, num)
                tkinter.messagebox.showinfo("the word is correct.", gen)
                n = n + 1
    except:
        pass

# Required function.


root = tk.Tk()
root.geometry("300x400")
root.title('find the word.')
root.minsize(250, 350)
root.maxsize(1000, 1000)
root.config(bg="black")
# Initial steps and configuring the internal environment.

LB1 = tk.Label(root, text='Enter letters:',
               font=fn, fg='white', bg="black")
LB1.place(relx=RELX*0+GAP, rely=RELY*0+GAP)

LB2 = tk.Label(root, text='Enter number:',
               font=fn, fg='white', bg="black")
LB2.place(relx=RELX*0+GAP, rely=RELY*2.5+GAP*2)
# Number and letter labels and tags.

EN1 = tk.Entry(root, font=fn, fg='white', bg='black')
EN1.place(relx=RELX*0+GAP, rely=RELY*0.9+GAP,
          relheight=RELHEI, relwidth=RELWE*3+GAP*4)

EN2 = tk.Entry(root, font=fn, fg='white', bg='black')
EN2.place(relx=RELX*0+GAP, rely=RELY*3+GAP*5,
          relheight=RELHEI, relwidth=RELWE*3+GAP*4)
# Getting input from the user for the number and letters.

BTN1 = tk.Button(root, font=fn, fg='black', bg='white',
                 text='generate', command=get_word)
BTN1.place(relx=RELX*3.2+GAP, rely=RELY*7+GAP *
           2, relheight=RELHEI, relwidth=RELWE)
# Build button(generator).

root.mainloop()
# Running a scheduled page.
