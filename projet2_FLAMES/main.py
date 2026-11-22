print ("HELLO; welcome to a FLAME Game")
Name1 = input ("enter a first name of your choice:").lower().replace(" ", "")
Name2 = input ("enter a second name of your choice:").lower().replace(" ", "")
print ("you have entered :" , Name1, "and" , Name2)
for lettre in set(Name1):
   if lettre in Name2:
      Name1= Name1.replace(lettre, "")
      Name2 = Name2.replace(lettre, "")
print("Name1 remaning" , Name1)
print("Name2 remaning" , Name2)