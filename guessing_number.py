import random

secret = random.randint(1, 10)
guess=0

print ("guess the number?!")

while guess != secret:
   guess=int(input("inter your guess"))

   if guess < secret:
    print("too low")
   elif guess > secret:
    print("too higee")
   else:
    print("congrstsssssss!!!!!!")
