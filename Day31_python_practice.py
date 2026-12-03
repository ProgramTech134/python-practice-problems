# Intermediate-Plus (Lines & Longest Line):demo.txt ko read karo, total lines count karo, aur check karo 
# ke kaun si line sab se zyada characters wali hai.

f =open("demo.txt" , "r")
count = 0 
max = 0
longest_line = ""

line1  = f.readline()
line1_character = len(line1)
count = count + 1 
if line1_character  > max :
  max = line1_character 
  longest_line = line1.strip()

line2  = f.readline()
line2_character = len(line2)
count = count + 1 
if line2_character  > max :
  max = line2_character 
  longest_line = line2.strip()

line3 = f.readline() 
line3_character = len(line3)
count = count + 1 
if line3_character  > max :
  max = line3_character 
  longest_line = line3.strip()
  

print("Total lines:" ,count)
print(max)
print(longest_line)

f.close()
