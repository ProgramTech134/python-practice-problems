# Write a function that takes a file_name, reads the file,
# and shows each line number along with 
# how many words are in that line.

def total_lines(file_name):
    f = open(file_name , "r")
    data = f.read()
    f.close()
    lines_in_file = data.splitlines()
    count = 0 
    for i in lines_in_file :
        count = count + 1 
        words =  i.split()
        print(f"line{count} : {len(words)} words")
    return f"Total lines :{count}"

file_name = input("Enter file_name :")
result = total_lines(file_name)
print(result)