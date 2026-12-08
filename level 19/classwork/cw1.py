# 1)

# მომხმარებელს შემოაყვანინეთ 10 რიცხვი და შეინახეთ თითოეული მასივში, თქვენი დავალებაა რომ ამ მასივიდან წაშალოთ დუბლიკატები (განმეორებითი ელემენტები) და დაბეჭდოთ ტერმინალში მასივი უნიკალური ელემენტებით.
new_list = []
for i in range(10):
    number = int(input("Enter a number:"))
    new_list.append(number)
unique_numbers = list(set(new_list))
print(unique_numbers)

