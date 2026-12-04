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