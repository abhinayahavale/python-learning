import random

choices = {
      0: "Rock",
      1: "Paper",
      2: "Scissors"
  }

player_score = 0
bot_score = 0
rounds = 0

print("Welcome to Rock Paper Scissors!")
print("0 = Rock, 1 = Paper, 2 = Scissors")
print("First to 3 wins or maximum 5 rounds!")

while rounds < 5 and player_score < 3 and bot_score < 3:
      print("\nRound:", rounds + 1)

      try:
          player = int(input("Enter your choice (0/1/2): "))
      except ValueError:
          print("Invalid input! Please enter a number.")
          continue

      if player not in choices:
          print("Invalid choice! Enter 0, 1, or 2.")
          continue

      bot = random.randint(0, 2)

      print("You chose:", choices[player])
      print("Bot chose:", choices[bot])

      rounds += 1

      if player == bot:
          print("It's a tie!")

      elif (player == 0 and bot == 2) or \
           (player == 1 and bot == 0) or \
           (player == 2 and bot == 1):
          print("You win this round!")
          player_score += 1

      else:
          print("Bot wins this round!")
          bot_score += 1

      print("Player score:", player_score)
      print("Bot score:", bot_score)

print("\n============ MATCH RESULT ===========")

if player_score > bot_score:
      print("Congratulations! You won the match!")
elif bot_score > player_score:
      print("Bot won the match! Better luck next time.")
else:
      print("The match is a tie!")

print("Total rounds played:", rounds)
print("Final score:", player_score, "-", bot_score)

