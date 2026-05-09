from pyzbar.pyzbar import decode
from PIL import Image

img = Image.open("/storage/emulated/0/Download/Barcode.png")
results = decode(img)

if not results:
    print("Tidak ada barcode terdeteksi")
else:
    for r in results:
        print("Data :", r.data.decode('utf-8'))
        print("Type :", r.type)
