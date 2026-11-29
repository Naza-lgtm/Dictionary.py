# IMPORTING THE DICTIONARIES
# This brings all the 5 dictionary files into main.py
from dictionaries.igbo import igbo
from dictionaries.hausa import hausa
from dictionaries.yoruba import yoruba
from dictionaries.esan import esan
from dictionaries.idoma import idoma
# STORING THE DICTIONARIES
all_dicts = {
    "1": ("igbo", igbo),
    "2": ("hauusa", hausa),
    "3": ("yoruba", yoruba),
    "4": ("esan", esan),
    "5": ("idoma", idoma),
}
#Welcome Menu
print("Welcome to Multilingual Dictionary!")
print("1. Igbo")
print("2. Hausa")
print("3. Yoruba")
print("4. Esan")
print("5. Idoma")

# PART 4 - Person 4 (Esan) - Ask user for choice and word
choice = input("Choose a language (1-5): ")
word = input("Enter English word to translate: ").lower()