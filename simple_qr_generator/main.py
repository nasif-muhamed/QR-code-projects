import qrcode
from pathlib import Path

# Get the directory where this script (main.py) is located
base_dir = Path(__file__).parent

# Create a new folder called 'qr_images' in that same directory
output_dir = base_dir / "qr_images"
output_dir.mkdir(exist_ok=True)  # create it if it doesn’t already exist

# Take input from user
url = input("Enter the URL: ").strip()
print('QR generation in progress....')

# Define the file path (for example, name the file after the domain or something fixed)
file_path = output_dir / "qrcode.png"

# Generate QR code
qr = qrcode.QRCode()
qr.add_data(url)
img = qr.make_image()

# Save the image
img.save(file_path)

print(f'QR Code was generated and saved to: {file_path}')
