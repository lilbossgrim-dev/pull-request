# importing the files into the main file so that they function correctly
from product import Product
from sale import Sale
from inventory import Inventory
from ticket import Ticket
from welcome import Welcome
from github import Github
from red import RedSocial
from animation import Animation
from qr import Qr
from proveedor import Proveedor


# create inventory
inventory = Inventory()


# create the proveedor
proveedor = Proveedor("Bimbo")
proveedor.proveedor_store()


# create animation
animation = Animation("Opening Store...")
animation.show_animation()


# create welcome user
welcome = Welcome("Welcome to StorePython")
welcome.welcome_user()


# create products
p1 = Product("1", "Pepsi 600", 25, 5)
p2 = Product("2", "Coca Cola 600", 25, 10)


# add products to inventory
inventory.add_product(p1)
inventory.add_product(p2)


# show inventory
inventory.show_products()


# create a sale
new_sale = Sale()


# sell
new_sale.add_products(p1, 2)
new_sale.add_products(p2, 2)


# show the total
total = new_sale.calculate_cut()

print(f"💰 Total: ${total}")


# show inventory after the sale
print("\n📦 Inventory after the sale:")
inventory.show_products()


# create ticket
ticket1 = Ticket(f"Pepsi 600 x2 = ${total}")
ticket2 = Ticket(f"Coca Cola 600 x5 = ${total}")


# show ticket
ticket1.show_ticket()
ticket2.show_ticket()


# farewell user
farewell = Welcome("Thanks for shopping at StorePython")
farewell.farewell_user()


# create red social
red_social = RedSocial("HyBridge Facebook")
red_social.show_redsocial()


# create my github
mygithub = Github("https://github.com/lilbossgrim-dev")
mygithub.show_mygithub()


# create farewell_animation
farewell_animation = Animation("Closing Store...")
farewell_animation.farewell_animation()


# create qr
qr = Qr("qr")
qr.show_qr()