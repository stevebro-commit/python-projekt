print ("HELLO; welcome to a FLAME Game")
while True :
  try :
    Name1 = input ("enter a first name of your choice:").lower().replace(" ", "")
    # it take to names as imput, convert them to a  Lowercase , and remove space
    if not Name1.isalpha():
       print ("please enter only Letters")
       continue
    break
  except ValueError :
     print ("please enter only Letters")
while True :
  try :
    Name2 = input ("enter a second name of your choice:").lower().replace(" ", "")
    if not Name2.isalpha():
       print ("please enter only Letters")
       continue
    break
  except ValueError :
      print ("please enter only Letters")
letters1 = list(Name1)
letters2 = list(Name2)
for letters in letters1[:]:
      if letters in letters2:
        letters1.remove(letters) # delete the letters and space between the rest letters 
        letters2.remove(letters)
n = len(letters1) + len(letters2) # count the remeaning letters 
print ("the remaining letters is" , n)
flame_liste = ["Friends" , "Love" , "Affectionate" , "Marriage" , "Enemies" , "Sibling"]
if n == 0:
  print("no Letters remaining no relationship")
else:
    index = 0
    while len (flame_liste) > 1:
        index = (index + n - 1) % len (flame_liste) 
        flame_liste.pop(index)
    print("your Relationship is" , flame_liste[0])
