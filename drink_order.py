def read_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("請輸入正整數。")
            continue

        if value > 0:
            return value
        print("請輸入正整數。")


def calculate_order(price, quantity, delivery):
    total = price * quantity
    discount = 20 if total >= 200 else 0
    delivery_fee = 30 if delivery else 0
    payable = total - discount + delivery_fee
    return total, discount, delivery_fee, payable


def main():
    price = read_positive_int("請輸入每杯單價：")
    quantity = read_positive_int("請輸入購買杯數：")

    delivery = input("需要外送嗎？(y/n)：").strip().lower()
    while delivery not in ("y", "n"):
        print("請輸入 y 或 n。")
        delivery = input("需要外送嗎？(y/n)：").strip().lower()

    total, discount, delivery_fee, payable = calculate_order(
        price, quantity, delivery == "y"
    )
    print(f"原價：{total} 元")
    print(f"折扣：{discount} 元")
    print(f"外送費：{delivery_fee} 元")
    print(f"應付金額：{payable} 元")


if __name__ == "__main__":
    main()