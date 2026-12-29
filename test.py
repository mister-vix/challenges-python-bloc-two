nb = int(input("enter a number: "))
if nb % 2 == 0:
    print("number is even")
else:
    print("number is odd")
# 
nb = int(input("enter a number: "))
if (nb>18):
    print("number is greater than 18")
elif nb == 18:
    print("equal to 18")
else:
    print("less than 18")
# 
note = float(input("enter your note: "))
if note >= 14:
    print("very good")
elif note >= 10:
    print("passed")
else:
    print("faild")
# 
note = float(input("enter your note: "))
if (note >= 0 and note <= 20):
    print("valid note: ")
else:
    print("invalid note")