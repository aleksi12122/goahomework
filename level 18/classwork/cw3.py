#  3)  https://www.codewars.com/kata/5259b20d6021e9e14c0010d4/train/python

#Complete the function that accepts a string parameter, and reverses each word in the string. All spaces in the string should be retained.

#Examples
#"This is an example!" ==> "sihT si na !elpmaxe"
#"double  spaces"      ==> "elbuod  secaps"


def reverse_words(text):
    result = ""
    words = ""
    for word in text :
        if word == " " :
            result += word[::-1] + " "
            word = ""
    else :
        words += word
    return result + word[::-1]

