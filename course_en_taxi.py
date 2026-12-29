price = float(input("Counter price: "))
time = int(input("Time (0 to 23): "))

if (price < 0):
    print("invalid price")
elif(time < 0 or time > 23):
    print("invalid time")
else:
    if time >= 20 or time < 6:
        price = price*1.5
    print(f"to pay: {price:.2f} DH")