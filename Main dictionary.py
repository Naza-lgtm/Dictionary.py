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
