
# 1) შექმენით tuple სადაც შეინახავთ მინიმუმ 10 ელემენტს, თქვენი დავალებაა რომ მთლიანი tuple დაშალოთ მნიშვნელობებად, პირველი ორი და ბოლო ორი შეინახოთ სპეციფიკურ ცვლადებში და დანარჩენი შუა ელემენტები rest ოპერატორის დახმარებით მასივში.


elements = (True, "aleksi", 23, 23, 89.8, False, "giorgi", 34, True, 23, 1, 43)

first_place, second_place, *elements1, second_to_last_place, last_place  =  elements

print(first_place)
print(second_place)
print(elements1)
print(second_to_last_place)
print(last_place)


