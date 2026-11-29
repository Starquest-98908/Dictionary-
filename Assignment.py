
nigerian_dictionary = {

    "Hausa": {
        "Hello": "Sannu",
        "Good morning": "Ina kwana",
        "Thank you": "Na gode",
        "Yes": "Eh",
        "No": "A'a",
        "Water": "Ruwa",
        "Food": "Abinci",
        "House": "Gida",
        "Book": "Littafi",
        "School": "Makaranta",
        "Child": "Yaro",
        "Mother": "Uwa",
        "Father": "Uba",
        "Sun": "Rana",
        "Moon": "Wata",
        "Fire": "Wuta",
        "Tree": "Itace",
        "Road": "Hanya",
        "Come": "Zo",
        "Go": "Tafi"
    },

    "Igbo": {
        "Hello": "Ndewo",
        "Good morning": "Ụtụtụ ọma",
        "Thank you": "Daalụ",
        "Yes": "Ee",
        "No": "Mba",
        "Water": "Mmiri",
        "Food": "Nri",
        "House": "Ụlọ",
        "Book": "Akwụkwọ",
        "School": "Ụlọ akwụkwọ",
        "Child": "Nwa",
        "Mother": "Nne",
        "Father": "Nna",
        "Sun": "Anyanwụ",
        "Moon": "Ọnwa",
        "Fire": "Ọkụ",
        "Tree": "Osisi",
        "Road": "Ụzọ",
        "Come": "Bịa",
        "Go": "Gaa"
    },

    "Yoruba": {
        "Hello": "Báwo",
        "Good morning": "Ẹ káàárọ̀",
        "Thank you": "Ẹ ṣé",
        "Yes": "Bẹ́ẹ̀ ni",
        "No": "Bẹ́ẹ̀ kọ́",
        "Water": "Omi",
        "Food": "Oúnjẹ",
        "House": "Ilé",
        "Book": "Ìwé",
        "School": "Ilé-ẹ̀kọ́",
        "Child": "Ọmọ",
        "Mother": "Ìyá",
        "Father": "Bàbá",
        "Sun": "Oòrùn",
        "Moon": "Òṣùpá",
        "Fire": "Iná",
        "Tree": "Igi",
        "Road": "Ọ̀nà",
        "Come": "Wá",
        "Go": "Lọ"
    },

    "Nigerian Pidgin": {
        "Hello": "How you dey",
        "Good morning": "Good morning",
        "Thank you": "Thank you",
        "Yes": "Yes",
        "No": "No",
        "Water": "Water",
        "Food": "Chop",
        "House": "House",
        "Book": "Book",
        "School": "School",
        "Child": "Pikin",
        "Mother": "Mama",
        "Father": "Papa",
        "Sun": "Sun",
        "Moon": "Moon",
        "Fire": "Fire",
        "Tree": "Tree",
        "Road": "Road",
        "Come": "Come",
        "Go": "Go"
    },

    "Fulfulde": {
        "Hello": "Jam waali",
        "Thank you": "A jaaraama",
        "Yes": "Eey",
        "No": "Alaa",
        "Water": "Ndiyam",
        "Food": "Nyaamdu",
        "House": "Suudu",
        "Book": "Deftere",
        "Child": "Suka",
        "Mother": "Inna",
        "Father": "Baaba",
        "Sun": "Naange",
        "Moon": "Lewru",
        "Fire": "Yiite",
        "Milk": "Kosam",
        "Dog": "Rawandu",
        "Come": "Ar",
        "Go": "Yah",
        "One": "Go'o",
        "Two": "Didi"
    }
    "idoma":{ "Hello": "Jam waali",
        "Thank you": "A jaaraama",
        "Yes": "Eey",
        "No": "Alaa",
        "Water": "Ndiyam",
        "Food": "Nyaamdu",
        "House": "Suudu",
        "Book": "Deftere",
        "Child": "Suka",
        "Mother": "Inna",
        "Father": "Baaba",
        "Sun": "Naange",
        "Moon": "Lewru",
        "Fire": "Yiite",
        "Milk": "Kosam",
        "Dog": "Rawandu",
        "Come": "Ar",
        "Go": "Yah",
        "One": "Go'o",
        "Two": "Didi"}
}


# Display the dictionary
for language, words in nigerian_dictionary.items():
    print("\n", language)
    print("-" * 25)

    for english, translation in words.items():
        print(english, ":", translation)
