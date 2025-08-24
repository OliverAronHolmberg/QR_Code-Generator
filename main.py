import qrcode



def generate_QR_code(text, file_name):
    qr = qrcode.QRCode(
        version = 3,
        error_correction = qrcode.constants.ERROR_CORRECT_L,
        box_size = 10,
        border = 4
    )
    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(file_name)


text = input("Type what you want the QR code to contain: ")

file_name = input("Write any name for the file: ")

generate_QR_code(text, file_name)
print(f"QR code saved as {file_name}")

