def reminder_log(file_name , note):
    with open(file_name ,"a") as f :
        f.write(note)
    return note 

file_name = input("Enter file_name :")
note = input("Enter note :")
result = reminder_log(file_name , note)
print(result)