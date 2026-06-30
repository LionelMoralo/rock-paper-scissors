import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

choice = [rock, paper, scissors]
user_input = int(input("What do you choose ? Type 0 for Rock, 1 for Paper, 2 for Scissors\n"))
computer_choice = random.choice(choice)
if user_input == 0:
    print(rock)
elif user_input == 1:
    print(paper)
else:
    print(scissors)

print("Computer Chose: \n")
if computer_choice == rock:
    print(rock)
elif computer_choice == paper:
    print(paper)
else:
    print(scissors)

if choice[user_input] == computer_choice:
    print("This is a draw")
elif user_input == 0 and computer_choice == paper:
    print("Computer wins ")
elif user_input == 0 and computer_choice == scissors:
    print("You win !")
elif user_input == 1 and computer_choice == rock:
    print("You win !")
elif user_input == 1 and computer_choice == scissors:
    print("Computer wins ")
elif user_input == 2 and computer_choice == rock:
    print("Computer wins !")
else:
    print("You win !")
