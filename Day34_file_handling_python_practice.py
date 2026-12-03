def start_with_letter(file_name , letter):
    f = open(file_name , "r")
    data = f.read()
    f.close()
    new_words = data.split()
    count = 0 
    for i in new_words :
        if i[0] == letter :
            print(i)
            count = count + 1 
    return f" total words ,{count} " 

letter = input("Enter word :") 
file_name = input("Enter file_name :") 
result = start_with_letter(file_name , letter) 
print(result)
    
