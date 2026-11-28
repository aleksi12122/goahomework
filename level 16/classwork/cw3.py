# 3)

# https://www.codewars.com/kata/57cebe1dc6fdc20c57000ac9/train/python


#Simple, given a string of words, return the length of the shortest word(s).
#String will never be empty and you do not need to account for different data types.



def find_short(s):

    words = s.split()
    
    shortest_word = len(words[0])
    
    for i in words:
        
        if len(i) < shortest_word:
            
            shortest_word = len(i)
            
    return shortest_word


