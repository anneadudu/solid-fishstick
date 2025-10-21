# ✅ QR Code Generator!
# Description: Generate a QR code from user input and save as PNG.

import qrcode

# Ask for data
data = input('Enter the text or URL: ').strip()

# Ask for filename
filename = input('Enter the filename (with .png): ').strip()

# Create QR code object
qr = qrcode.QRCode(
    box_size=10,
    border=4
)

# Add data and generate QR code
qr.add_data(data)
qr.make(fit=True)

# Create image and save
image = qr.make_image(fill_color='black', back_color='white')
image.save(filename)

print('✅ QR code saved as', filename)
