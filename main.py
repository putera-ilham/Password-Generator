import json
from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
from pandas.core.config_init import pc_east_asian_width_doc
import pyperclip


# ---------------------------- PASSWORD GENERATOR ------------------------------- #
import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']



### --- COMPREHENSION LIST OF RANDOM LETTERS, SYMBOLS & NUMBERS --- ###
def gen_password():
    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
    password_num = [choice(numbers) for _ in range(randint(2, 4))]

    password_list = password_letters + password_symbols + password_num
    shuffle(password_list)

    password = "".join(password_list)
    password_entry.insert(0, password)
    pyperclip.copy(password)


# ---------------------------- SAVE PASSWORD ------------------------------- #
### --- SAVE FUNCTION--- ###
def save():
    website = website_entry.get()
    email = email_user_entry.get()
    password = password_entry.get()
    new_data = {
        website: {
        "email": email,
            "password": password
        }
    }

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oi!", message="C'mon don't leave it empty")
    else:
        try:
            with open("data.json", "r") as data_file:
                #Read old data
                data = json.load(data_file)
        except FileNotFoundError:
            with open("data.json", "w") as data_file:
                json.dump(new_data, data_file, indent=4)
        else:
            # Update old data with new data
            data.update(new_data)

            with open("data.json", "w") as data_file:
                #Saving updated data
                json.dump(data, data_file, indent=4)
        finally:
            website_entry.delete(0, END)
            password_entry.delete(0, END)

# ---------------------------- FIND PASSWORD ------------------------------- #
### --- FIND PASSWORD FUNCTION --- ###
def find_password():
    website = website_entry.get()
    try:
        with open("data.json") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo(title="Really?",
                            message="You know you need to put in the info first right?")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title=website, message=f"Email: {email}"
                                                       f"\nPassword:{password}")
        else:
            messagebox.showinfo(title="Dementia much?",
                                message=f"{website} not even in here in the first place")


# ---------------------------- UI SETUP ------------------------------- #
### --- WINDOW--- ###
window = Tk()
window.title("Password Manager")
window.config(padx=100, pady=100)


### --- CANVAS--- ###
canvas = Canvas(width=200, height=200, highlightthickness=0)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=1)


### --- TITLE LABEL --- ###
website_label = Label(text="Website:")
website_label.grid(row=1, column=0, sticky="E")

email_user_label = Label(text="Email/Username:")
email_user_label.grid(row=2, column=0, sticky="E")

password_label = Label(text="Password:")
password_label.grid(row=3, column=0, sticky="E")


### --- ENTRIES --- ###
website_entry = Entry(width=35)
website_entry.grid(row=1, column=1, sticky="EW")
website_entry.focus()

email_user_entry = Entry(width=35)
email_user_entry.grid(row=2, column=1, columnspan=2, sticky="EW")
email_user_entry.insert(0, "myemail.com")

password_entry = Entry(width=21)
password_entry.grid(row=3, column=1, sticky="EW")


### --- BUTTONS --- ###
gen_password_button = Button(text="Generate Password", command=gen_password)
gen_password_button.grid(row=3, column=2, sticky="EW")

add_button = Button(text="Add", width=36, command=save)
add_button.grid(row=4, column=1, columnspan=3, sticky="EW")

search_button = Button(text="Search", command=find_password)
search_button.grid(row=1, column=2,sticky="EW")





window.mainloop()