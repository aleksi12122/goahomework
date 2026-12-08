# 2) შექმენით ორი set, რომლებშიც შეინახავთ თქვენი საყვარელი ფილმების სახელებს (თითოეულში მინიმუმ 5 ფილმი). დაამატეთ ორივე set-ში ერთი ახალი 
# ფილმი, წაშალეთ ერთ-ერთი ფილმი პირველი set-იდან და დაბეჭდეთ საბოლოოდ მიღებული ორივე set და მათი გაერთიანება.

films_n1 = {"memento", "shutter island", "inception", "interstellar", "scent of a woman"}
films_n2 = {"dune", "fury", "john wick", "matri", "shawshank redemption", "project hail mary"}

films_n1 = list(films_n1)
films_n1.append("goodfellas")
films_n1.pop(2)
films_n1 = set(films_n1)

films_n2 = list(films_n2)
films_n2.insert(3, "minority report")
films_n2 = set(films_n2)

print(films_n1)
print(films_n2)
print(films_n1.union(films_n2))
