TEXTS = [
    """Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.""",
    """At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.""",
    """The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present."""
]

users = {
    "bob": 123,
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}

username = input("username: ")
password = input("password: ")

if str(users.get(username)) != password:
    print("Wrong username or password.")
    quit()
    

print(
    f"""{30*"-"}
Welcome to the app, {username}.
We have {len(TEXTS)} texts to be analyzed."""
)

text_number = input(
    f"""{30*"-"}
Please enter a number (integer) between 1 and {len(TEXTS)} to select: """
)
if not (text_number.isdigit() and 0 < int(text_number) <= len(TEXTS)):
    print(f"You did not enter integer number between 1 and {len(TEXTS)}, ending...")
    quit()

chosen_text = TEXTS[int(text_number) - 1]  

for _ in [",", ".", "-"]:
    chosen_text = chosen_text.replace(_, " ")
split_text = chosen_text.split()

number_of_words = len(split_text)
titlecase_words = 0
uppercase_words = 0
lowercase_words = 0
number_strings = 0
number_sum = 0

for slovo in split_text:
    if slovo.istitle():
        titlecase_words += 1
    elif slovo.isupper():
        uppercase_words += 1
    elif slovo.islower():
        lowercase_words += 1
    elif slovo.isdigit():
        number_strings += 1
        number_sum += int(slovo)

words_length = dict()

for word in split_text:
    if len(word) in words_length:
        words_length[len(word)] += 1
    else:
        words_length[len(word)] = 1

words_length_sorted = sorted(words_length.items())
max_length = max(words_length.values()) + 5
cif_count = len(str(max_length)) + 1

print(
    f"""{30*"-"}
There are {number_of_words} words in the selected text.
There are {titlecase_words} titlecase words.
There are {uppercase_words} uppercase words.
There are {lowercase_words} lowercase words.
There are {number_strings} numeric strings.
The sum of all numbers is: {number_sum}
{30*"-"}
LEN | OCCURENCES | NUMBER
{30*"-"}"""
)
for key, value in words_length_sorted:
    print(
        f"{str(key).rjust(cif_count)}|{str(int(value)*"*").ljust(max_length)}|{value}"
    )