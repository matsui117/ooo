from search import search_products


def main() -> None:
    products = [
        {"name": "Notebook Pro", "price": 2_400},
        {"name": "Pen Set", "price": 500},
        {"name": "NOTEBOOK Mini", "price": 800},
        {"name": "Pocket Notebook", "price": 400},
    ]

    for keyword, max_price in [("note", 800), ("eraser", 800)]:
        print(f"検索: {keyword}（上限 {max_price:,} 円）")
        results = search_products(products, keyword, max_price)
        if results:
            for product in results:
                print(f"{product['name']}: {product['price']:,} 円")
        else:
            print("該当商品なし")


if __name__ == "__main__":
    main()
