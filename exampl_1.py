while True:
    a = input("შეიყვანეთ წელიწადის დღეების რაოდენობა")
    if not a.isdigit():
        print("გთხოვთ შეიყვანოთ რიცხვი!")
        continue
    b = int(a)
    if b <= 0:
        print("გთხოვთ შეიყვანოთ ნატურალური დადებითი რიცხვი!")
        continue
    break
if (b % 400==0) or (b % 4==0 and b % 100!=0):
    print(f"{b}წელიწადი არის ნაკიანი.")
else:
    print(f"{b} წელიწადი არ არის ნაკიანი")