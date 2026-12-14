# Problem J1 Concert Tickets
B = int(input("Number of tickets Bessa wants to buy"))
T = int(input("Total tickets concert"))
P = int(input("Already purchased tickets"))

if B > T - P:
    print("N")
if B <= T - P:
    print("Y", T - B -P)