from tkinter import Entry, Label, Tk, StringVar, Button

window = Tk()
window.title("Dictionary")
window.geometry('1000x1000')

entry = Entry(window)
entry.pack()

result = StringVar()
result_label = Label(window, textvariable=result)
result_label.pack()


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

"igala": {
    "Good morning": "Olo-du-du",
    "Good afternoon": "Ọlọ'rọka",
    "Good evening": "Ọla'nẹ",
    "Good night": "Ch'odudu du",
    "Goodbye": "Ch'ẹgbatugba",
    "Welcome": "Ọlalẹ",
    "How are you?": "Awẹle",
    "Thank you": "Nago",
    "Friend": "Onuku",
    "Father": "Atah",
    "Mother": "Iye",
    "Child": "Ọma",
    "Brother/Sister": "Ọmaye",
    "Husband": "Ọkọ",
    "Wife": "Ọya",
    "Rice": "Ochikapa",
    "Yam": "Uchu",
    "Beans": "Ẹgwa",
    "Cassava": "Abacha",
    "Maize": "Akpa",
    "Orange": "Alemu",
    "Banana": "Ọgede",
    "One": "Ookaa",
    "Two": "Eji",
    "Three": "Ẹta",
    "Four": "Ẹlẹ",
    "Five": "Ẹlu"
},
"igbo": {
    "hello": "Ndewo",
    "Good morning": "Ụtụtụ ọma",
    "Thank you": "Daalụ",
    "Please": "Biko",
    "Water": "Mmiri",
    "Food": "Nri",
    "House": "Ụlọ",
    "School": "Ụlọ akwụkwọ",
    "Book": "Akwụkwọ",
    "Friend": "Enyi",
    "Love": "Ịhụnanya",
    "Mother": "Nne",
    "Father": "Nna",
    "Child": "Nwa",
    "Sun": "Anyanwụ",
    "Moon": "Ọnwa",
    "Fire": "Ọkụ",
    "Tree": "Osisi",
    "Come": "Bịa",
    "Go": "Gaa"
 },
"yoruba": {
        "hello": "Bawo",
        "good morning": "E kaaro",
        "thank you": "E se",
        "please": "Jowo",
        "water": "Omi",
        "food": "Ounje",
        "house": "Ile",
        "school": "Ile-iwe",
        "book": "Iwe",
        "friend": "Ore",
        "love": "Ife",
        "mother": "Iya",
        "father": "Baba",
        "child": "Omo",
        "sun": "Oorun",
        "moon": "Osupa",
        "fire": "Ina",
        "tree": "Igi",
        "come": "Wa",
        "go": "Lo"
    } 
}

def search_word(word):
    matches = []
    for language, words in Dictionary.items():
        for english, translated in words.items():
            if english.lower() == word.lower():
                matches.append(f"{language}: {translated}")

    if matches:
        result.set("\n".join(matches))
    else:
        result.set("not in the dictionary")

button = Button(window, text="Translate", command=lambda: search_word(entry.get().strip()))
button.pack()
window.mainloop()

