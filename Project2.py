import random

guessNumber=random.randint(1,100)
a=-1
totalGuess=1
while a!=guessNumber:
    a=int(input("Guess the number: "))
    if(a<=0):
        print("The number is between range 1-100")
        continue
    if(a>guessNumber):
        print("Lower Number please: ")
        totalGuess+=1
    else:
        print("Higher Number please: ")
        totalGuess+=1  
print(f"You have guessed the number {guessNumber} correctly in {totalGuess} attemps")