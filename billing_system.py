print("*"*15,"Happy Restaurant","*"*15)
print("Menu")
print("Dhosa  - rs: 30")
print("Idly   - rs: 10")
print("Pongal  - rs: 30")
idly=10
dhosa=30
pongal=30
total=0
order_details=""
menu=["idly","pongal","dhosa"]
print("="*30)
while True:
    your_order=input("Enter your order: ").lower()
    how_many=int(input("Enter the quanity: "))
    if your_order=="idly":
        cost= how_many*idly
        total+=cost
        order_details+=f"{your_order.capitalize():<5} {how_many:<5} {cost}\n"
    elif your_order=="dhosa":
        cost = how_many*dhosa
        total+=cost
        order_details+=f"{your_order.capitalize():<5} {how_many:<5} {cost}\n"
    elif your_order=="pongal":
        cost = how_many*pongal
        total+=cost
        order_details+=f"{your_order.capitalize():<5} {how_many:<5} {cost}\n"
    else:
        print("Your order is not available")
    more =input("Do you want to order more? (yes/no):").lower()
    if more == "no":
        break
print("="*30)
print(" "*15,"BILL"," "*15)
print("-"*30)
print(f"{'Item':<5} {'Qty':<5} {'Total':<5}")
print(order_details,end=" ")
print("-"*30)
print(f"{'Sub Total':<20} {total}")
gst=(total*5)/100
print(f"{'GST (5%)':<20} {gst}")
if total>=900:
 discount=(total*10)/100
 amount=total-discount+gst
 print("Discount for order more than rs.900    ",discount)
 print(f"{'Final Amount':<10} {amount}")
else:
 print(f"{'Final Amount':<10} {total+gst}")
print("="*30)
print("Thank you, Visit again")
