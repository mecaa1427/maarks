name = input("enter ur name")
marks= list(map(int,input("enter ur marks").split()))
usn = input("enter ur usn")
percentage = sum(marks)/5

if min(marks) > 35:
    elgibility = "Pass"
else:
    elgibility = "Fail"

print("Name:", name)
print("Marks:", marks)
print("USN:", usn)
print("Percentage:", percentage)
print("Eligibility:", elgibility)