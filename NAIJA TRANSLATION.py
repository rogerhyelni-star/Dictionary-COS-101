from tkinter import Entry, Label, Tk, StringVar, Button

window = Tk()
window.title("Dictionary")
window.geometry('1000x1000')

entry = Entry(window)
entry.pack()

result = StringVar()
result_label = Label(window, textvariable=result)
result_label.pack()

def search_word(word):
    if word not in dictionary:
        result.set("not in the dictionary")
    else:
        result.set(dictionary[word])


button = Button(window, text="Translate", command=lambda: search_word(entry.get()))
button.pack()
Dictionary = {
 "bura": {
        "Enter": "Lekwa",
        "pinch": "Mbiryà",
        "sell": "delemtà",
        "millet": "Yari",
        "roast": "Ptsà",
        "see": "Wùtà",
        "seed": "Wùlfù",
        "lock": "Tsawa",
        "believe": "Mbersa",
        "unroll": "Shara",
        "accompany": "Pwàra",
        "bathe": "Peremtà",
        "pay": "Ntemta",
        "cook": "Ndàtà",
        "beer": "Mbàl",
        "scratch": "Kwahà",
        "laugh": "Kumshi",
        "market": "Kwasuku",
        "hide": "Dùwàri",
        "king": "Kuhyi"
    },

"tiv": {
    "God": "Aôndo",
    "water": "Mngu",
    "heart": "Ishima",
    "land": "Tar",
    "food": "Utyo",
    "friend": "Or",
    "child": "Wan",
    "father": "Ter",
    "mother": "Mama",
    "woman": "Kwase",
    "man": "Ortar",
    "seed": "Ikyav",
    "strength": "Ikyume",
    "people": "Mhemba",
    "person": "Ior",
    "sky": "Aondo",
    "sun": "Iyuhe",
    "moon": "Ikyondo",
    "house": "Usha",
    "king": "Tor"
},
window.mainloop()
