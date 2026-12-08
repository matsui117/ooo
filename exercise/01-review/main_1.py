from discount import calculate_discount
from shipping import calculate_shipping
from subtotal import calculate_subtotal


def main() -> None:
    unit_price = 1_250
    quantity = 4
    is_member = True
    region = "遠方"

    subtotal = calculate_subtotal(unit_price, quantity)
    discount = calculate_discount(subtotal, is_member)
    discounted_amount = subtotal - discount
    shipping = calculate_shipping(discounted_amount, region)

    print(f"小計: {subtotal:,} 円")
    print(f"割引額: {discount:,} 円")
    print(f"割引後の商品代金: {discounted_amount:,} 円")
    print(f"送料: {shipping:,} 円")
    print(f"合計: {discounted_amount + shipping:,} 円")


if __name__ == "__main__":
    main()
