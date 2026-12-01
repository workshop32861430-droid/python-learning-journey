#PYTHON QUIZ GAME
questions = (
    "TOTAL NO. OF PLANETS IN OUR SOLAR SYSTEM? ",
    "WORLD'S BIGGEST RIVER? ",
    "WHO DISCOVERED GRAVITY?",
    "SI UNIT OF FORCE?",
    "WHO IS INDIA'S BIGGEST SUPER STAR?"
)

options = (
    ("A.7" ,"B.8", "C.10" ,"D.9"),
    ("A.NILE" ,"B.GANGA", "C.NARMADA", "D.KAVERI"),
    ("A.NEWTON", "B.EINSTEIN", "C.HEISENBERG", "D.TESLA"),
    ("A.TESLA", "B.NEWTON", "C.GAUSS", "D.JOULES"),
    ("A.ALLU ARJUN", "B.MAHESH BABU", "C.NTR", "D.PRABHAS")
)

answers = ("B", "A", "A", "B", "D")
guesses = []
score = 0
question_num = 0

for question_num in range(len(questions)):
    print("--------------------------------")
    print(questions[question_num])
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A,B,C,D): ").upper()
    guesses.append(guess)
        
    if guess == answers[question_num]:
            score += 1
            print("correct")
    else:
            print("incorrect")
            print(f"{answers[question_num]} is the correct answer")

print('-------------------------------')
print("          RESULTS            ")
print("--------------------------------")

print("answers:", end = " ")
for answer in answers:
      print(answer, end=" ")


print("guasses:", end = " ")
for guess in guesses:
      print(guess, end=" ")
score = int(score / len(questions) * 100)
print(f"your score: {score}")
            
