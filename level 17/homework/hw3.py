#  4) შექმენით tuple, რომელშიც ერთი და იგივე სიტყვა რამდენჯერმე იქნება გამოყენებული (მაგალითად: "Python", "HTML", "Python", "CSS", "Python"). გამოიყენეთ count() მეთოდი, რათა გაიგოთ, რამდენჯერ გვხვდება კონკრეტული სიტყვა tuple-ში. ასევე გამოიყენეთ index() მეთოდი, რათა იპოვოთ ამ სიტყვის პირველი გამოჩენის ინდექსი.


names = ("Python", "HTML", "Python", "CSS", "Python")

print(names.count("Python"))
print(names.count("HTML"))
print(names.count("CSS"))


print(names.index("CSS"))
print(names.index("HTML"))
print(names.index("Python"))


