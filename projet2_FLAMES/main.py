print ("HELLO; welcome to a FLAME Game")
while True :# force the User to enter what is valid according to the instruction
    Name1 = input ("enter a first name of your choice:").lower().replace(" ", "")
    #  convert the name to a  Lowercase , and remove space 
    if not Name1.isalpha():# check if the name contains only alphabetic characters.
       print ("please enter only Letters")
       continue
    break
while True :
    Name2 = input ("enter a second name of your choice:").lower().replace(" ", "")
    if not Name2.isalpha():
       print ("please enter only Letters")
       continue
    break
letters1 = list(Name1) # convert the string to a list
letters2 = list(Name2)
for letters in letters1[:]:
      if letters in letters2:
        letters1.remove(letters) 
        letters2.remove(letters)
n = len(letters1) + len(letters2) # count the total numbers of remeaning letters 
print ("the remaining letters is" , n)
flame_liste = ["Friends" , "Love" , "Affectionate" , "Marriage" , "Enemies" , "Sibling"]
if n == 0 :
  print("no Letters remaining , no relationship")
else:
    index = 0
    while len (flame_liste) > 1:
        index = (index + n - 1) % len (flame_liste) 
        flame_liste.pop(index)
    print ("the relationship between" , Name1 , "and" , Name2 , "is" , flame_liste[0])
