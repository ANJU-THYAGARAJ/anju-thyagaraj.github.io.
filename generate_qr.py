
import qrcode

# Correct portfolio URL
portfolio_url = "https://anju-thyagaraj.github.io/anju-thyagaraj.github.io./"

# QR code configuration
qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4
)

# Add portfolio URL
qr.add_data(portfolio_url)
qr.make(fit=True)

# Generate QR code image
img = qr.make_image(
    fill_color="black",
    back_color="white"
)

# Save QR code
img.save("portfolio-qr.png")

print("QR code generated successfully!")
print("Portfolio URL:", portfolio_url)
