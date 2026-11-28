name = input("enter ur name")
marks= list(map(int,input("enter ur marks").split()))
percentage = sum(marks)/5

if min(marks) > 35:
    elgibility = "Pass"
else:
    elgibility = "Fail"

print("Name:", name)
print("Marks:", marks)
print("Percentage:", percentage)
print("Eligibility:", elgibility)