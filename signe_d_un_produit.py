nb1 = int(input("first number: "))
nb2 = int(input("second number: "))
if nb1 == 0 or nb2 == 0:
    print("Null Product")
elif((nb1 > 0 and nb2 > 0) or (nb1 < 0 and nb2 < 0)):
    print("Positive Product")
else:
    print("Negative Product")