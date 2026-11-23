print ("HELLO; welcome to a FLAME Game")
Name1 = input ("enter a first name of your choice:").lower().replace(" ", "")
Name2 = input ("enter a second name of your choice:").lower().replace(" ", "")
print ("you have entered :" , Name1, "and" , Name2)
for lettre in (Name1):
   if lettre in Name2:
      Name1= Name1.replace(lettre, "")
      Name2 = Name2.replace(lettre, "")
print("Name1 remaning" , Name1)
print("Name2 remaning" , Name2)
nombre1 = len (Name1)
nombre2 = len (Name2)
n = nombre1 + nombre2
print ("the remeaning letters is" , n)
flame_liste = ["Friends" , "Love" , "Affectionate" , "Mariage" , "Enemies"]
index = 0
while len (flame_liste) > 1:
   index = (index + n - 1) % len (flame_liste) 
   flame_liste.pop(index)
print("your Relationship is" , flame_liste[0])
