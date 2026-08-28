class Qr:

    def __init__(self, qr):
        self.qr = qr

    def show_qr(self):
        print(self.qr + ".png")

# this is just an example; it doesn't generate a PNG i’ve done some research on my own, and there is a way to convert your QR code into a PNG using the example below
# import qrcode - this is the library; you need to install it in your terminal like this for it to work - pip install qrcode[pil]
# img = qrcode.make("Hola qr")
# img.save("qr.png")
# print("QR create: qr.png")

# and this needs to go in your main file; in my case, it would go in `main.py`
# qr = Qr("Hola qr")
# qr.show_qr()