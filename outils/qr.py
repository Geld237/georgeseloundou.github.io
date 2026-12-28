"""Crée le QR code d'une adresse web.
Usage : python outils/qr.py URL fichier.png
Prérequis : pip install "qrcode[pil]"
"""
import sys
import qrcode

if len(sys.argv) != 3:
    sys.exit("Usage : python outils/qr.py URL fichier.png")
url, sortie = sys.argv[1], sys.argv[2]
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=10, border=2)
qr.add_data(url)
qr.make(fit=True)
qr.make_image(fill_color="#1e4d3a", back_color="white").save(sortie)
print("QR code enregistré :", sortie)
