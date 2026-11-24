# 1)

def sum_possitives(array) :
    total = 0

    for x in array :
        if x > 0 :
            total += x
    return total

print(sum_possitives([12, -555, 877, 654, -34, 87, -46]))

