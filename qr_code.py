import qrcode
from PIL import Image
qr =qrcode.QRCode(version=1,error_correction=qrcode.constants.ERROR_CORRECT_H, box_size=15, border=5)

qr.add_data("https://vinitprotfolio.netlify.app/")

qr.make(fit=True)

img= qr.make_image(fill_color="black", back_color="white")
img.save("VinitProtfolio.png")

print("QR code generated sucessfully")