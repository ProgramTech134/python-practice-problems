def check_prime(num):

    if num <= 1 :
        return False
     
    for i in range(2 , num):
         if num % i == 0 :
            return False
        
    return "not prime"
        
print(check_prime(7))


# Reverse String: Ek function jo ek string (text) le aur usko ulta karke return kare (e.g., "python" -> "nohtyp").

def reverse_string(a):
   result =  a[-1 :-11 :-1]
   return result

print(reverse_string("Noorfatima"))


def count_vowel(a):
    count = 0 
    for char in a :
        if char in "aeiou":
            count = count + 1 
    return count

print(count_vowel("python"))
    
def check_palindrome(a):
    reverse = ""
    for char in a :
        reverse = char + reverse
    if reverse == a :
        return "palindrome"
    else :
        return "non palindrome"

print(check_palindrome("radar"))

# List Max: Ek function jo numbers ki aik list le aur usmein se sabse bara number 
# find karke de (max() function use kiye baghair logic likhni hai)

def max_num(list):
    
    min1 = min(list)
    return min1

print(max_num(list = [3 ,7 ,9 ,10 ,5]))


# Ek chota sa test code likhein jahan local aur global variable ka naam same ho aur dekhein output kya aata hai.

letter = "word"
def num(numbers):
    letter = "sentence"
    return letter 

result = num(letter)
print(result)
print(letter)

def profile(**kwargs):

    return kwargs 

name = input("Enter name :")
city = input("Enter city :")
semester = int(input("Enter semester :"))
result = profile(name = name ,city = city ,semester = semester)
print(result)


# Ek function banayein jisme *args aur **kwargs dono hon aur sahi docstring likhi ho

def material(*args ,**kwargs ):

    return args , kwargs 

result  = material("akaza" , "tanjiro" ,"naruto" ,name = "kawal" ,City = "tokyo" ,semester = "3rd")

print(result)


# Ek function jo list of dictionaries (jaise students ke marks) le aur top scorer ka naam return kare.
def marks_of_student(students):
    if not students:
        return None 
    top_student = students[0]

    for student in students:
        if student["marks"] > top_student["marks"]:
             top_student = student
    return top_student["name"]

students_data = [
    {"name" :"saba" ,"Marks" :35},
    {"name" :"kawal" ,"Marks" :90},
    {"name" :"mehwish" ,"Marks" :30},
    {"name" :"maria" ,"Marks" :56},
]

result = marks_of_student(students_data)
print(result)