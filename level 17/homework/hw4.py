# 5) შექმენით tuple, რომელშიც შეინახავთ 5 ადამიანის სახელს. გამოიყენეთ unpacking და *rest, რათა პირველი ორი სახელი ცალკე ცვლადებში შეინახოთ, ხოლო დანარჩენი სახელები ერთ ცვლადში მოათავსოთ. ტერმინალში გამოიტანეთ პირველი ორი სახელი ცალ-ცალკე, ხოლო rest-ში არსებული სახელები for ციკლის გამოყენებით სათითაოდ გამოიტანეთ.


person_names = ("Elene", "Aleqsi", "Zura", "Giorgi", "Saba")

name1, name2, *other_names = person_names

print(name1)
print(name2)

for names in other_names :
    print(names)

