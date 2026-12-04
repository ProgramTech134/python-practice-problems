# A Python script that searches a text file for a given word, prints whether it was found, 
# and returns how many times it appears.
def find_word(file_name , word):
   
    f = open(file_name , "r")
    data = f.read()
    new_word = data.split()
    f.close()
    count = new_word.count(word)

    if word in new_word:
        print("yes word found")
        
    else :
        print("not word found")
    return count

file_name = input("Enter filename :")
word = input("Enter word:")
result = find_word(file_name , word)
print(result)