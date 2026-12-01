marks=int(input("Please enter the marks"))
if marks>= 90:
    grade=("A+")
elif (marks<90 and marks>=70):
    grade="B"
else:
    grade="failed"
print (grade)