price = int(input("請輸入每杯單價："))
quantity = int(input("請輸入購買杯數："))

total = price * quantity
discount = 0

if total >= 200:
    discount = 20

print(f"原價：{total} 元")
print(f"折扣：{discount} 元")
print(f"應付金額：{total - discount} 元")