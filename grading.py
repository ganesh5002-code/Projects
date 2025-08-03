# grading students marks
mark_1 = int(input("Enter the first mark"))
mark_2 = int(input("Enter the second mark"))
mark_3 = int(input("Enter the third mark"))
mark_4 = int(input("Enter the fourth mark"))
mark_5 = int(input("Enter the fifth mark"))

sum = mark_1+mark_2+mark_3+mark_4+mark_5
average = sum/5
print("Your average score is", average)

if average>=91 and average<=100:
    print("You got an A+")
elif average>=81 and average<91:
    print("You got an A")
elif average>=71 and average<81:
    print("You got a B+")
elif average>=61 and average<71:
    print("You got a B")
elif average>=51 and average<61:
    print("You got a C+")
elif average>=41 and average<51:
    print("You got a D")
else:
    print("You got an E")