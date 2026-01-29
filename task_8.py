def validate_age(age):
    if 18 <= age <= 150:
        if age < 65:
            return "adult"
        return "senior"
    return "invalid"


x = 10
y = 20
z = 30

if x < y < z:
    print("Increasing sequence")