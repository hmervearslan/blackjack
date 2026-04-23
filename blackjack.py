import random
cardlist = ["1", "2", "3", "4", "5", "6", "7", "8", "9","10", "Q", "J", "K", 
         "1", "2", "3", "4", "5", "6", "7", "8", "9","10", "Q", "J", "K", 
         "1", "2", "3", "4", "5", "6", "7", "8", "9","10", "Q", "J", "K",
         "1", "2", "3", "4", "5", "6", "7", "8", "9","10", "Q", "J", "K"]

def get_card(a):
    card = random.choice(cardlist)
    a.append(card)
    cardlist.remove(card)

PlayerCards = []
ComputerCards = []
PlayerCardScore = 0
ComputerCardScore = 0


get_card(ComputerCards)
print(ComputerCards)
get_card(ComputerCards)

for i in range(0,2):
    get_card(PlayerCards)
print(PlayerCards)

cont = input("Do you want another card? 'y' for yes, 'n' for no: \n")

while cont == 'y':
    get_card(PlayerCards)
    print(PlayerCards)
    cont = input("Do you want another card? 'y' for yes, 'n' for no: \n")


for c in PlayerCards:
    if c == "Q" or c == "J" or c == "K":
       PlayerCardScore += 10
    else:
        PlayerCardScore += int(c)

for d in ComputerCards:
    if d == "Q" or d == "J" or d == "K":
       ComputerCardScore += 10
    else:
        ComputerCardScore += int(d)

if "1" in PlayerCards:
    if PlayerCardScore+10<22:
        PlayerCardScore+=10
    else:
        None
else:
    None

if "1" in ComputerCards:
    if ComputerCardScore+10<22:
        ComputerCardScore+=10
    else:
        None
else:
    None

if ComputerCardScore < 17:
    get_card(ComputerCards)
    ComputerCardScore = 0
    for d in ComputerCards:
        if d == "Q" or d == "J" or d == "K":
            ComputerCardScore += 10
        else:
            ComputerCardScore += int(d)
else:
    None

print(f"The house's cards are {ComputerCards} and score is {ComputerCardScore}")
print(f"The player's cards are {PlayerCards} and score is {PlayerCardScore}")

if PlayerCardScore == ComputerCardScore:
    print("Tie")
elif (PlayerCardScore > 21) & (ComputerCardScore>21):
    print("Tie")
elif PlayerCardScore > 21:
    print("Player loses the game. Bust")
elif ComputerCardScore>21:
    print("The house loses the game. Bust")
elif PlayerCardScore>ComputerCardScore:
    print("Player wins the game")
else:
    print("The house wins the game")