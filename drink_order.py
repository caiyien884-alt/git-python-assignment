price = int(input("請輸入每杯單價："))
quantity = int(input("請輸入購買杯數："))

total = price * quantity
discount = 0

if total >= 200:
    discount = 20

delivery = input("需要外送嗎？(y/n)：").strip().lower()
while delivery not in ("y", "n"):
    print("請輸入 y 或 n。")
    delivery = input("需要外送嗎？(y/n)：").strip().lower()
delivery_fee = 30 if delivery == "y" else 0
payable = total - discount + delivery_fee

print(f"原價：{total} 元")
print(f"折扣：{discount} 元")
print(f"外送費：{delivery_fee} 元")
print(f"應付金額：{payable} 元")