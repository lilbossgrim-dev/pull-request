import datetime


class Sale:

    def __init__(self):
        self.items = []
        self.date = datetime.datetime.now()

    def add_products(self, product, amount):

        if product.stock >= amount:

            self.items.append({
                "product": product,
                "amount": amount
            })

            product.stock -= amount

            print(f"✅ Agregado: {product.name} (x{amount})")

        else:
            print(f"❌ Stock insuficiente: {product.name}")

    def calculate_cut(self):

        return sum(
            item["product"].price * item["amount"]
            for item in self.items
        )