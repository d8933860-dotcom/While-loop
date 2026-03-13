score = 0
question = 1

while question <= 5:
     if question ==1:
          print("Q1: What is the capital of UK?")
          answer = input("a) Paris  b) London  c) Rome :")

          if answer.lower() == "b" or answer.lower() == "London":
               print("Correct!")
               score = score + 1
          else:
               print("Wrong! Correct answer is London")

     elif question == 2:
           print("Q1: Which game is a purchasable game?")
           answer = input("a) COD  b) Black ops 6  c) Roblox :")

           if answer.lower() == "b" or answer.lower() == "Black ops 6":
               print("Correct!")
               score = score + 1
           else:
               print("Wrong! Correct answer is Black ops 6")

     elif question == 3:
           print("Q1: Which game is a creative game?")
           answer = input("a) COD  b) Among us  c) Minecraft :")

           if answer.lower() == "c" or answer.lower() == "Minecraft":
               print("Correct!")
               score = score + 1
           else:
               print("Wrong! Correct answer is Minecraft")

     elif question == 4:
           print("Q1: What app can u buy perks for a server?")
           answer = input("a) Whatsapp  b) Discord  c) Instagram :")

           if answer.lower() == "b" or answer.lower() == "Discord":
               print("Correct!")
               score = score + 1
           else:
               print("Wrong! Correct answer is Discord")
