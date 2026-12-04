def longest_word(file_name):
    f = open(file_name , "r")
    data = f.read()
    f.close()
    new_word = data.split()
    longest = new_word[0]

    for i in new_word:
        if len(i) > len(longest) :
            longest = i 
    length_of_word = len(longest)

    return f"This is the longest word in this file : {longest} length of this word :{length_of_word}" 

file_name = input("Enter file_name :")
result =  longest_word(file_name)
print(result)



