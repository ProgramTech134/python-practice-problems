# Ek function jo check kare ke koi number prime hai ya nahi (True/False).
# def prime(num):
#     if num <= 1:
#         return False 
#     for i in range(2 ,num):
#         if num % i == 0 :
#             return False 

#     return True

# print(prime(56))
# print(prime(6))
# print(prime(7))
    
    
#____________\\\\\\______________Alternative___________/////________________________________  
# def prime(num):
#   if num <= 1:
#     return False

#   for i in range(2, int(num**0.5) + 1):
#     if num % i == 0:
#       return False

#   return True


# result = prime(7)
# print(result)

# _______________________________________code__________________________________________________

#Ek lambda function jo kisi number ko 10 se multiply kare

# multiply_of_10 = lambda a : a * 10 
# print(multiply_of_10(5))

#___________________________code_______________________________________________________________

# Table_of_num = lambda  num , i : num * i 

# num = int(input("Enter num: "))

# for i in range(1 ,11):
#  print(num , "x" ,i , "=",Table_of_num(num ,i))

#______________________________________code_no_5_______________________________________________

# Ek lambda function jo do numbers ka product nikale

# product_of_nums = lambda a,b : a*b 

# a = int(input("Enter a :"))
# b = int(input("Enter b :"))

# print(product_of_nums(a , b))


# nums = [1, 6, 2, 8, 4, 6, 5]

# odd_nums = list(filter(lambda x: x % 2 != 0, nums))

# print(odd_nums)

student_marks = [88 ,45 ,92 ,61 ,30]
def summerized_scores(scores):
    passed = 0 
    failed = 0
    total = 0  
    if len(scores) == 0:
        return "list is empty"
    
    for i in scores:
        total = total + i
        if i >= 50 :
            passed = passed + 1
            
        else : 
            failed = failed + 1
    average = total / len(scores)
    return f"passes student:{passed } ,failed student {failed} ,Average of students: {average} , total students :{len(scores)}"
    
        


print(summerized_scores(student_marks))


