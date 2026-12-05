# https://www.codewars.com/kata/545a4c5a61aa4c6916000755/train/python


#As a part of this Kata, you need to create a function that when provided with a triplet, returns the index of the numerical element that lies between the other two elements.The input to the function will be an array of three distinct numbers (Haskell: a tuple).



def gimme(arr):
    sorted_arr = sorted(arr)
    middle_place = sorted_arr[1]
    index_place = arr.index(middle_place)
    return index_place


print(gimme([12, 34, -11]))

