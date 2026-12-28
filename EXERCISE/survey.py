
import tkinter as tk
from tkinter import ttk

# Main window
window = tk.Tk()
window.title("IQ Test")
window.geometry("700x500")

# Variables
name_var = tk.StringVar()
q1_var = tk.StringVar()
q2_var = tk.StringVar()
q3_var = tk.StringVar()
q4_var = tk.StringVar()
q5_var = tk.StringVar()

correct_answers = [
    "Yes",
    "42",
    "9",
    "PACIFIC",
    "Snake"
]


# Function to show pages
def show_page(page):
    for p in [welcome_page, quiz_page, result_page]:
        p.pack_forget()

    page.pack(fill="both", expand=True)


# Validate name before continuing
def validate_name():
    if name_var.get().strip() == "":
        name_error.config(text="Please enter your name before continuing.")
    else:
        name_error.config(text="")
        show_page(quiz_page)


# Submit function
def submit_survey():

    user_answers = [
        q1_var.get(),
        q2_var.get(),
        q3_var.get(),
        q4_var.get(),
        q5_var.get()
    ]

    #Validation checks
    unanswered = []

    for i in range(len(user_answers)):
        if user_answers[i].strip() == "":
            unanswered.append(str(i + 1))

    if unanswered:
        quiz_error.config(
            text="Please answer question(s): " + ", ".join(unanswered)
        )
        return

    quiz_error.config(text="")

    #Calculate score
    score = 0

    for i in range(len(correct_answers)):
        if user_answers[i].strip().casefold() == correct_answers[i].casefold():
            score += 1

    # IQ results
    if score == 5:
        iq_result = "Einstein!"
    elif score == 4:
        iq_result = "a Genius!"
    elif score == 3:
        iq_result = "an Intellectual."
    elif score == 2:
        iq_result = "the Average Rando."
    elif score == 1:
        iq_result = "an 11 Year Old..."
    else:
        iq_result = "a Newborn..."

    #Display results
    result_label.config(
        text=f"Thank you, {name_var.get().strip()}!\nYour score is {score}/5"
    )

    iq_label.config(
        text=f"You have the IQ of {iq_result}"
    )

    show_page(result_page)


# PAGE 1:WELCOME PAGE
welcome_page = tk.Frame(window, bg="Mediumpurple1")

welcome_label = tk.Label(
    welcome_page,
    text="Welcome to the IQ Test",
    font=("Calibri", 28, "bold"),
    bg="Mediumpurple3"
)
welcome_label.pack(pady=30)

name_label = tk.Label(
    welcome_page,
    text="Enter your name:",
    font=("Calibri", 16),
    bg="Mediumpurple1"
)
name_label.pack(pady=10)

name_entry = tk.Entry(
    welcome_page,
    textvariable=name_var,
    font=("Calibri", 16)
)
name_entry.pack(pady=10)

# Name validation error message
name_error = tk.Label(
    welcome_page,
    text="",
    font=("Arial", 11),
    fg="red",
    bg="Mediumpurple1"
)
name_error.pack()

cont_button = tk.Button(
    welcome_page,
    text="Continue",
    font=("Calibri", 16),
    bg="Mediumpurple3",
    command=validate_name
)
cont_button.pack(pady=20)


# PAGE 2: QUESTIONS PAGE
quiz_page = tk.Frame(window, bg="lightblue1")

label_heading = tk.Label(
    quiz_page,
    text="IQ Test",
    font=("Arial", 24, "bold"),
    bg="lightblue1"
)
label_heading.grid(row=0, column=0, columnspan=2, pady=15)

# Question 1
tk.Label(
    quiz_page,
    text="1. If all Bloops are Razzies, and all Razzies are Lazzies, are all Bloops definitely Lazzies?",
    font=("Arial", 12),
    bg="lightblue1",
    wraplength=600
).grid(row=1, column=0, columnspan=2, sticky="w", padx=15, pady=5)

tk.Radiobutton(
    quiz_page, text="Yes", variable=q1_var, value="Yes",
    bg="lightblue1"
).grid(row=2, column=0, sticky="w", padx=20)

tk.Radiobutton(
    quiz_page, text="No", variable=q1_var, value="No",
    bg="lightblue1"
).grid(row=2, column=1, sticky="w")

# Question 2
tk.Label(
    quiz_page,
    text="2. What number comes next in the series: 2, 6, 12, 20, 30?",
    font=("Arial", 12),
    bg="lightblue1"
).grid(row=3, column=0, columnspan=2, sticky="w", padx=15, pady=5)

tk.Entry(
    quiz_page,
    textvariable=q2_var,
    font=("Arial", 12)
).grid(row=4, column=0, sticky="w", padx=15)

# Question 3
tk.Label(
    quiz_page,
    text="3. A farmer has 17 sheep. All but 9 run away. How many sheep are left?",
    font=("Arial", 12),
    bg="lightblue1",
    wraplength=600
).grid(row=5, column=0, columnspan=2, sticky="w", padx=15, pady=5)

tk.Entry(
    quiz_page,
    textvariable=q3_var,
    font=("Arial", 12)
).grid(row=6, column=0, sticky="w", padx=15)

# Question 4
tk.Label(
    quiz_page,
    text="4. Rearrange the letters 'CIFAIPC' to form a word.",
    font=("Arial", 12),
    bg="lightblue1"
).grid(row=7, column=0, columnspan=2, sticky="w", padx=15, pady=5)

tk.Entry(
    quiz_page,
    textvariable=q4_var,
    font=("Arial", 12)
).grid(row=8, column=0, sticky="w", padx=15)

# Question 5
tk.Label(
    quiz_page,
    text="5. Which one of the five is least like the other four?",
    font=("Arial", 12),
    bg="lightblue1"
).grid(row=9, column=0, columnspan=2, sticky="w", padx=15, pady=5)

ttk.Combobox(
    quiz_page,
    textvariable=q5_var,
    values=["Dog", "Mouse", "Lion", "Snake", "Elephant"],
    state="readonly",
    font=("Arial", 12)
).grid(row=10, column=0, sticky="w", padx=15)

# Question validation error message
quiz_error = tk.Label(
    quiz_page,
    text="",
    font=("Arial", 11),
    fg="red",
    bg="lightblue1"
)
quiz_error.grid(row=11, column=0, columnspan=2, pady=5)

# Navigation buttons
tk.Button(
    quiz_page,
    text="Back",
    font=("Calibri", 12),
    bg="lightblue",
    command=lambda: show_page(welcome_page)
).grid(row=12, column=0, pady=15)

tk.Button(
    quiz_page,
    text="Submit",
    font=("Calibri", 12),
    bg="lightblue",
    command=submit_survey
).grid(row=12, column=1, pady=15)


# PAGE 3: RESULTS PAGE
result_page = tk.Frame(window, bg="LightCoral")

result_label = tk.Label(
    result_page,
    text="Thank you for completing the IQ Test!",
    font=("Arial", 22, "bold"),
    bg="IndianRed2"
)
result_label.pack(pady=30)

iq_label = tk.Label(
    result_page,
    text="",
    font=("Calibri", 26, "bold"),
    bg="LightCoral"
)
iq_label.pack(pady=10)


# Show welcome page first
show_page(welcome_page)

window.mainloop()
