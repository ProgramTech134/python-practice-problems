# _______________________________________________________________________________________________
# ________________________________________________code 1_________________________________________

student = {"Name" : "John" , "Age" : 20 , "courses" : ["Math" ,"English" ,"Bio"]}
print(student)


student.update({"City" : "Los angeles"})
print(student)

# ________________________________________________code _2____________________________________________

fruit_prices = {"Apple" : 120 , "Grapes" : 80 , "Banana" : 100 , "Orange" : 40 , "Mango" : 70}
for keys , values in fruit_prices.items():
    print(f"The price of {keys} is {values}")

# _________________________________________________code 3 _____________________________________________

fruit_prices = {"Apple" : 120 , "Grapes" : 80 , "Banana" : 100 , "Orange" : 40 , "Mango" : 70}
Fruit_name = input("Enter fruit name :")
if Fruit_name  in fruit_prices :
    print(f"The price of {Fruit_name} is " , fruit_prices[Fruit_name])
else : 
    print("item not found")