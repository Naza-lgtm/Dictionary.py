from tkinter import *

# IMPORT DICTIONARIES
from dictionaries.igbo import igbo
from dictionaries.hausa import hausa
from dictionaries.yoruba import yoruba
from dictionaries.esan import esan
from dictionaries.idoma import idoma

# ALL DICTIONARIES
all_dicts = {
    "Igbo": igbo,
    "Hausa": hausa,
    "Yoruba": yoruba,
    "Esan": esan,
    "Idoma": idoma
}
# MAIN WINDOW
window = Tk()
window.title("Multilingual Dictionary")
window.geometry("600x500")
window.configure(bg="black")

# HEADING
Label(
    window,
    text="Multilingual Dictionary",
    font=("Arial", 18, "bold"),
    bg="black",
    fg="white"
).pack(pady=20)
# LANGUAGE DROPDOWN
Label(
    window,
    text="Select Language:",
    font=("Arial", 12),
    bg="black",
    fg="white"
).pack()

languages = ["Igbo", "Hausa", "Yoruba", "Esan", "Idoma"]

selected_language = StringVar()
selected_language.set("Select Language")

OptionMenu(
    window,
    selected_language,
    *languages
).pack(pady=10)

# WORD INPUT
Label(
    window,
    text="Enter English Word:",
    font=("Arial", 12),
    bg="black",
    fg="white"
).pack()

word_entry = Entry(window, font=("Arial", 14), width=30)
word_entry.pack(pady=10)

# TRANSLATION FUNCTION
def translate():
    word = word_entry.get().lower().strip()
    language = selected_language.get()

    if language not in all_dicts:
        result_label.config(text="Please select a language.")

    elif word == "":
        result_label.config(text="Please enter a word.")

    else:
        dictionary = all_dicts[language]
        result = dictionary.get(word)

        if result:
            result_label.config(
                text=f"English Word: {word}\nTranslation: {result}"
            )
        else:
            result_label.config(
                text=f"'{word}' not found in {language} dictionary."
            )
# TRANSLATE BUTTON
Button(
    window,
    text="TRANSLATE",
    font=("Arial", 12, "bold"),
    command=translate
).pack(pady=20)

# RESULT
result_label = Label(
    window,
    text="Translation will appear here.",
    font=("Arial", 13),
    bg="black",
    fg="white"
)
result_label.pack(pady=20)

# RUN APPLICATION
window.mainloop()