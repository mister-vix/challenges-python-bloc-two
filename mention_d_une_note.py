note = int(input("Note sur 20 : "))

if note < 10 and note >= 0:
    print("Non admis")
elif note >= 10 and note < 12:
    print("Passable")
elif note >= 12 and note < 14:
    print("Assez bien")
elif note >= 14 and note < 16:
    print("bien")
elif note >= 16 and note <= 20:
    print("Très bien")
else:
    print("Note invalide")