score1 = float(input("Enter score for course 1: "))
score2 = float(input("Enter score for course 2: "))
score3 = float(input("Enter score for course 3: "))
score4 = float(input("Enter score for course 4: "))
score5 = float(input("Enter score for course 5: "))
average = (score1 + score2 + score3 + score4 + score5) / 5
if score1 < 0 or score2 < 0 or score3 < 0 or score4 < 0 or score5 < 0:
    print("Invalid score!")
elif average >= 85:
    print("Grade: A - Excellent")
elif average >= 75:
    print("Grade: B - Good")
elif average >= 55:
    print("Grade: C - Pass")
else:
    print("Grade: F - Fail")
