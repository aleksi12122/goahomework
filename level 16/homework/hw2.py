#2) შექმენით წინადადება, რომელშიც სიტყვები ერთმანეთისგან მძიმით იქნება გამოყოფილი (მაგალითად: Python,JavaScript,HTML,CSS).
#  გამოიყენეთ split(","), რათა ტექსტი ცალკეულ ელემენტებად დაყოთ. მიღებული სიის სიგრძე და თითოეული ელემენტი გამოიტანეთ ტერმინალში.


sentance = "Python,JavaScript,HTML,CSS"

split_sentance = sentance.split(",")

for words in split_sentance :
    print(words)


