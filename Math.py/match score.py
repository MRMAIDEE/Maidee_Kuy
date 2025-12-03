score = int(input("Enter your score: "))

match score :
    case s if s >= 80:
        print("Grade A")
    case s if s >= 70:
        print("Grade B")
    case s if s >= 60:
        print("Grade C")
    case s if s >= 50:
        print("Grade D")
    case _:
        print("Grade F")