# 3) შექმენით tuple სადაც შეინახავთ მინიმუმ 5 სახელს, თქვენი დავალბეაა, რომ მეორე ინდექსზე მდგომი სახელი ჩაანაცვლოთ თქვენი სახელით.



names = ("zura", "nino", "giorgi", "nika", "elene")

names = names[:2] + ("aleksi",) + names[3:]

print(names)

