def unique_words( file_name):
   f = open(file_name , "r")
   data = f.read()
   f.close()
   new_words = data.split()
   count = 0 
   unique = []
   for i in new_words:
       count = count + 1 
       if i not in unique :
           unique.append(i)
       

   return f"Unique_words {len(unique)} count :{count}"

file_name = input("Enter file_name :")

result = unique_words( file_name) 
print(result)