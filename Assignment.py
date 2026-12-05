import tkinter as tk
from tkinter import ttk

# =================================
# NIGERIAN MULTILINGUAL DICTIONARY
# =================================

dictionary = {
    "Hello": {
        "Hausa": "Sannu",
        "Igbo": "Ndewo",
        "Yoruba": "Báwo",
        "Nigerian Pidgin": "How you dey",
        "Fulfulde": "Jam waali"
    },
    "Good morning": {
        "Hausa": "Ina kwana",
        "Igbo": "Ụtụtụ ọma",
        "Yoruba": "Ẹ káàárọ̀",
        "Nigerian Pidgin": "Good morning",
        "Fulfulde": "Jam waali"
    },
    "Thank you": {
        "Hausa": "Na gode",
        "Igbo": "Daalụ",
        "Yoruba": "Ẹ ṣé",
        "Nigerian Pidgin": "Thank you",
        "Fulfulde": "A jaaraama"
    },
    "Yes": {
        "Hausa": "Eh",
        "Igbo": "Ee",
        "Yoruba": "Bẹ́ẹ̀ ni",
        "Nigerian Pidgin": "Yes",
        "Fulfulde": "Eey"
    },
    "No": {
        "Hausa": "A'a",
        "Igbo": "Mba",
        "Yoruba": "Bẹ́ẹ̀ kọ́",
        "Nigerian Pidgin": "No",
        "Fulfulde": "Alaa"
    },
    "Water": {
        "Hausa": "Ruwa",
        "Igbo": "Mmiri",
        "Yoruba": "Omi",
        "Nigerian Pidgin": "Water",
        "Fulfulde": "Ndiyam"
    },
    "Food": {
        "Hausa": "Abinci",
        "Igbo": "Nri",
        "Yoruba": "Oúnjẹ",
        "Nigerian Pidgin": "Chop",
        "Fulfulde": "Nyaamdu"
    },
    "House": {
        "Hausa": "Gida",
        "Igbo": "Ụlọ",
        "Yoruba": "Ilé",
        "Nigerian Pidgin": "House",
        "Fulfulde": "Suudu"
    },
    "Book": {
        "Hausa": "Littafi",
        "Igbo": "Akwụkwọ",
        "Yoruba": "Ìwé",
        "Nigerian Pidgin": "Book",
        "Fulfulde": "Deftere"
    },
    "School": {
        "Hausa": "Makaranta",
        "Igbo": "Ụlọ akwụkwọ",
        "Yoruba": "Ilé-ẹ̀kọ́",
        "Nigerian Pidgin": "School",
        "Fulfulde": "Makaranta"
    },
    "Child": {
        "Hausa": "Yaro",
        "Igbo": "Nwa",
        "Yoruba": "Ọmọ",
        "Nigerian Pidgin": "Pikin",
        "Fulfulde": "Suka"
    },
    "Mother": {
        "Hausa": "Uwa",
        "Igbo": "Nne",
        "Yoruba": "Ìyá",
        "Nigerian Pidgin": "Mama",
        "Fulfulde": "Inna"
    },
    "Father": {
        "Hausa": "Uba",
        "Igbo": "Nna",
        "Yoruba": "Bàbá",
        "Nigerian Pidgin": "Papa",
        "Fulfulde": "Baaba"
    },
    "Sun": {
        "Hausa": "Rana",
        "Igbo": "Anyanwụ",
        "Yoruba": "Oòrùn",
        "Nigerian Pidgin": "Sun",
        "Fulfulde": "Naange"
    },
    "Moon": {
        "Hausa": "Wata",
        "Igbo": "Ọnwa",
        "Yoruba": "Òṣùpá",
        "Nigerian Pidgin": "Moon",
        "Fulfulde": "Lewru"
    },
    "Fire": {
        "Hausa": "Wuta",
        "Igbo": "Ọkụ",
        "Yoruba": "Iná",
        "Nigerian Pidgin": "Fire",
        "Fulfulde": "Yiite"
    },
    "Tree": {
        "Hausa": "Itace",
        "Igbo": "Osisi",
        "Yoruba": "Igi",
        "Nigerian Pidgin": "Tree",
        "Fulfulde": "Lekki"
    },
    "Road": {
        "Hausa": "Hanya",
        "Igbo": "Ụzọ",
        "Yoruba": "Ọ̀nà",
        "Nigerian Pidgin": "Road",
        "Fulfulde": "Laawol"
    },
    "Come": {
        "Hausa": "Zo",
        "Igbo": "Bịa",
        "Yoruba": "Wá",
        "Nigerian Pidgin": "Come",
        "Fulfulde": "Ar"
    },
    "Go": {
        "Hausa": "Tafi",
        "Igbo": "Gaa",
        "Yoruba": "Lọ",
        "Nigerian Pidgin": "Go",
        "Fulfulde": "Yah"
    }
}


# =================================
# SEARCH FUNCTION
# =================================

def search_word(event=None):

    query = search_entry.get().strip().casefold()

    results_box.delete("1.0", tk.END)

    if not query:
        results_box.insert(tk.END, "Type a word to begin searching.")
        return

    found = False

    for english, translations in dictionary.items():

        # Search English words
        if query in english.casefold():

            found = True

            results_box.insert(
                tk.END, f"\n  {english.upper()}\n"
            )

            results_box.insert(tk.END, "-" * 38 + "\n")

            for language, translation in translations.items():

                results_box.insert(
                    tk.END,
                    f"  {language}:  {translation}\n"
                )

        # Search translated words
        else:
            for language, translation in translations.items():

                if query in translation.casefold():

                    found = True

                    results_box.insert(
                        tk.END,
                        f"\n  {translation} ({language})\n"
                    )

                    results_box.insert(
                        tk.END,
                        f"  English: {english}\n"
                    )

                    results_box.insert(tk.END, "-" * 38 + "\n")

    if not found:
        results_box.insert(
            tk.END,
            "\n  Word not found.\n\n"
            "  Try another word."
        )


def clear_search():

    search_entry.delete(0, tk.END)
    results_box.delete("1.0", tk.END)
    results_box.insert(tk.END, "Type a word to begin searching.")


# =================================
# MAIN WINDOW
# =================================

root = tk.Tk()

root.title("Nigerian Dictionary")
root.geometry("650x650")
root.minsize(400, 500)
root.configure(bg="#101827")


# =================================
# TITLE
# =================================

title = tk.Label(
    root,
    text="NIGERIAN DICTIONARY",
    font=("Arial", 24, "bold"),
    fg="#38BDF8",
    bg="#101827"
)

title.pack(pady=(25, 5))


subtitle = tk.Label(
    root,
    text="Five Languages. One Dictionary.",
    font=("Arial", 11),
    fg="white",
    bg="#101827"
)

subtitle.pack(pady=5)


# =================================
# SEARCH BAR
# =================================

search_frame = tk.Frame(
    root,
    bg="#1E293B",
    padx=10,
    pady=10
)

search_frame.pack(
    fill="x",
    padx=25,
    pady=20
)

search_entry = tk.Entry(
    search_frame,
    font=("Arial", 16),
    bg="#F8FAFC",
    fg="#111827",
    relief="flat"
)

search_entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=10
)

search_entry.bind("<KeyRelease>", search_word)

clear_button = tk.Button(
    search_frame,
    text="Clear",
    command=clear_search,
    bg="#EF4444",
    fg="white",
    font=("Arial", 10, "bold"),
    relief="flat"
)

clear_button.pack(side="right", padx=(8, 0), ipady=8)


# =================================
# RESULTS AREA
# =================================

result_title = tk.Label(
    root,
    text="SEARCH RESULTS",
    font=("Arial", 13, "bold"),
    fg="#38BDF8",
    bg="#101827"
)

result_title.pack(pady=5)

results_box = tk.Text(
    root,
    font=("Arial", 13),
    bg="#1E293B",
    fg="white",
    relief="flat",
    wrap="word",
    padx=15,
    pady=15
)

results_box.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=10
)

results_box.insert(
    tk.END,
    "Type a word to begin searching."
)

results_box.config(state="disabled")

# Allow search results to update
def search_word(event=None):

    query = search_entry.get().strip().casefold()

    results_box.config(state="normal")
    results_box.delete("1.0", tk.END)

    if not query:
        results_box.insert(tk.END, "Type a word to begin searching.")
        results_box.config(state="disabled")
        return

    found = False

    for english, translations in dictionary.items():

        if query in english.casefold():

            found = True

            results_box.insert(tk.END, f"\n{english.upper()}\n")
            results_box.insert(tk.END, "=" * 35 + "\n")

            for language, translation in translations.items():
                results_box.insert(
                    tk.END,
                    f"\n{language}: {translation}"
                )

            results_box.insert(tk.END, "\n")

        else:
            for language, translation in translations.items():

                if query in translation.casefold():

                    found = True

                    results_box.insert(
                        tk.END,
                        f"\n{translation} ({language})\n"
                    )

                    results_box.insert(
                        tk.END,
                        f"English: {english}\n"
                    )

    if not found:
        results_box.insert(tk.END, "\nWord not found.")

    results_box.config(state="disabled")


search_entry.bind("<KeyRelease>", search_word)

root.mainloop()
            
