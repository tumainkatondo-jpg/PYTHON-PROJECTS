# Grade program calculation

score = int(input("Enter your score: "))

if score < 0 or score > 100:
    print("Invalid score")
elif score >= 90:
    print("You have grade A")
elif score >= 85:
    print("you have B+")
elif score >= 80:
     print("you have B-")
elif score >= 70:
    print("You have grade C")
elif score >= 60:
    print("You have grade D")
else:
    print("You have grade F")