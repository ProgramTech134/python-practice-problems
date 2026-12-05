# Python file handling practice script ("w" write mode, f-strings, and functions) 
# that takes student details as input and 
# saves them to todo.txt.

def  Daily_To_Do_List_Saver(student_name , student_age , student_class):
  All_detail = f"\nstudent_name : {student_name}  \nstudent_age : {student_age}  \nstudent_class : {student_class}"
  with open("todo.txt" ,"w") as f :
        f.write(All_detail)

  return  All_detail

student_name = input("Enter student name :")
student_age = input("Enter student age :")
student_class = input("Enter student class :")

result = Daily_To_Do_List_Saver(student_name , student_age , student_class)
print(result)
    
