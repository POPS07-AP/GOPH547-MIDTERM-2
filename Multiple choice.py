# Part I - Multiple Choice Answers (letters only)

answers = [
    "a, c",           # Q1
    "a, b",           # Q2
    "a, c, d",     # Q3
    "b",           # Q4
    "e",           # Q5
    "a, b",        # Q6
    "b",           # Q7
    "a, b, c, d",  # Q8
    "a, b",        # Q9
    "c",           # Q10
    "b, c, e",     # Q11 (bonus)
    "c, e"         # Q12 (bonus)
]

for i, ans in enumerate(answers, 1):
    print(f"{i}. {ans}")