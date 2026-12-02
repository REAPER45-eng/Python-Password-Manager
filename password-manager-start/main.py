import tkinter as tk
from tkinter import messagebox
import random
import pyperclip

# ---------------------------- PASSWORD GENERATOR ------------------------------- #

def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    nr_letters = random.randint(8, 10)
    nr_symbols = random.randint(2, 4)
    nr_numbers = random.randint(2, 4)

    password_letters = [random.choice(letters) for _ in range(nr_letters)]

    password_symbols = [random.choice(symbols) for _ in range(nr_symbols)]

    password_numbers = [random.choice(numbers) for _ in range(nr_numbers)]

    password_list = password_letters + password_symbols + password_numbers

    random.shuffle(password_list)

    password = "".join(password_list)

    password_input.insert(0, password)
    pyperclip.copy(password)



# ---------------------------- SAVE PASSWORD ------------------------------- #

def save():
    website_info = website_input.get()
    password_info = password_input.get()
    email_info = email_input.get()

    if len(website_info) == 0 or len(password_info) == 0:
        messagebox.showerror("Error", "Please enter all required information")

    else:

        is_ok = messagebox.askokcancel(title=website_info,
                                       message=f"Details entered: \n Email: {email_info} \nPassword: {password_info} \nIs it ok to save?")

        if is_ok:
            website_input.delete(0, 'end')
            password_input.delete(0, 'end')

            with open('data.txt', 'a') as file:
                file.write(f'{website_info} | {email_info} | {password_info}\n')


# ---------------------------- UI SETUP ------------------------------- #

window = tk.Tk()

window.title("Password Manager")
window.config(padx=50,pady=20)


window.geometry("500x400")
canvas = tk.Canvas(width=700,height=1100 )


logo_img = tk.PhotoImage(file="logo.png")


canvas.create_image(100,100,image=logo_img)

canvas.place(x=110,y=30)

website_label = tk.Label(text="Website:",font=("Arial",15))
website_label.place(x=20,y=250)

website_input = tk.Entry(width=30,font=("Arial",15))
website_input.place(x=115,y=250)
website_input.focus_force()


email_label = tk.Label(text="Email/Username:",font=("Arial",15))
email_label.place(x=-8,y=280)

email_input = tk.Entry(width=30,font=("Arial",15))
email_input.place(x=115,y=280)
email_input.insert(0,"josephcox510@gmail.com")


password_label = tk.Label(text="Password:",font=("Arial",15))
password_label.place(x=16,y=310)

password_input = tk.Entry(width=13,font=("Arial",15))
password_input.place(x=115,y=310)

generate_password_button = tk.Button(text="Generate Password", command=generate_password)
generate_password_button.place(x=248,y=310)

add_button = tk.Button(text="Add", width="28", command=save)
add_button.place(x=113,y=340)




















window.mainloop()