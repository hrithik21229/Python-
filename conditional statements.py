
age = 18
if age >= 18:
    print("You are an adult")

score = 45
if score >= 50:
    print("Pass")
else:
    print("Fail")

grade = 75
if grade >= 90:
    print("A")
elif grade >= 80:
    print("B")
elif grade >= 70:
    print("C")
else:
    print("F")

num = 10
if num > 0:
    if num % 2 == 0:
        print("Positive even number")
    else:
        print("Positive odd number")


x = 5
if x > 0 and x < 10:
    print("x is between 0 and 10")

result = "Adult" if age >= 18 else "Minor"
print(result)