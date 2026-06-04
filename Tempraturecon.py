def cels_to_fahren(c):
    return (9/5) * c + 32

def fahren_to_cels(f):
    return (5/9) * (f - 32)

choice = input("Enter C for Cels or F for Fahren: ")

if choice.upper() == "C":
    c = float(input("Enter Cels: "))
    print("Fahren =", cels_to_fahren(c))

elif choice.upper() == "F":
    f = float(input("Enter Fahren: "))
    print("Cels =", fahren_to_cels(f))

else:
    print("Invalid Choice")