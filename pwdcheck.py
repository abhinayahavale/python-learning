password = input("Enter your password: ")
length = len(password)
digits = [c for c in password if c.isdigit()]
uppercase = [c for c in password if c.isupper()]
lowercase = [c for c in password if c.islower()]
special = [c for c in password if not c.isalnum()]
print("\n ---------- password Analysis --------- ")
print("password Length:",length)
print("Digits Count:",len(digits))
print("uppercase count:",len(uppercase))
print("lowercase count:",len(lowercase))
print("special Characters count:",len(special))
if (length >= 8 and
    len(digits) >= 1 and
    len(uppercase) >= 1 and
    len(lowercase) >=1):
    print("\n password Strength: strong")
else:
    print("\npassword strength: weak")
    if length < 8:
        print("password must have at least 8 characters")
        if len(digits) == 0:
            print("password needs a digit")
            if len(uppercase) == 0:
                print("password needs an uppercase letter")
                if len(lowercase) == 0:
                    print("password needs a lowercase letter")

