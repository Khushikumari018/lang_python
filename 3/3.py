dict1={
    "prem":"love",
    "sapna":"dream",
    "kaam":"work",
    "Namaste":"Hello",
    "Sundar":"beautiful"
}
def lookup_word():
    word = input("enter a hindi word")
    translation = dict1.get(word)
    if translation:
        print(translation)
    else:
        print("doesnot exist")
lookup_word()
