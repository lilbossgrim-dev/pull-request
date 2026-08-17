class Inventory:

    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)
        print(f"✅ Producto agregado: {product.name}")

    def show_products(self):
        for product in self.products:
            print(
                f"{product.code} | "
                f"{product.name} | "
                f"${product.price} | "
                f"Stock: {product.stock}"
            )