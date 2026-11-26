print ("HELLO; welcome to a FLAME Game")
Name1 = input ("enter a first name of your choice:").lower().replace(" ", "")
 # it take to names as imput, convert them to a  Lowercase , and remove space
Name2 = input ("enter a second name of your choice:").lower().replace(" ", "")
print ("you have entered :" , Name1, "and" , Name2)
for letters in (Name1):
   if letters in Name2:
      Name1= Name1.replace(letters, "") # delete the letters and space between the rest letters 
      Name2 = Name2.replace(letters, "")
print("the rest of Name1 is" , Name1)
print("the rest of Name 2 is" , Name2)
n = len(Name1) + len(Name2) # count the remeaning letters 
print ("the remeaning letters is" , n)
flame_liste = ["Friends" , "Love" , "Affectionate" , "Marriage" , "Enemies" , "Sibling"]
if n == 0:
  print("your relationship is", flame_liste[0])
else:
 index = 0
while len (flame_liste) > 1:
   index = (index + n - 1) % len (flame_liste) 
   flame_liste.pop(index)
print("your Relationship is" , flame_liste[0])
