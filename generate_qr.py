import qrcode

# Replace this with your actual website URL
url = "https://google.com"

# Generate QR code
qr = qrcode.QRCode(
    version=1,  # controls the size of the QR
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=10,
    border=4,
)
qr.add_data(url)
qr.make(fit=True)

# Create an image from the QR Code instance
img = qr.make_image(fill_color="black", back_color="white")

# Save the image file
img.save("my_static_qr.png")

print("QR code saved as my_static_qr.png")
# To run this script, ensure you have the 'qrcode' library installed. You can install it using pip:
# pip install qrcode[pil]