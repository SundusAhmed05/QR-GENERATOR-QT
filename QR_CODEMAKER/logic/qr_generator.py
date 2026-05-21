import qrcode


def generate_qr_code(text):
    qr_image = qrcode.make(text)
    qr_image.save("assets/qr_code.png")
    return "assets/qr_code.png"


def format_qr_text(qr_type, text):
    if qr_type == "Website":
        if not text.startswith("http"):
            text = "https://" + text

    elif qr_type == "Email":
        text = "mailto:" + text

    elif qr_type == "Phone":
        text = "tel:" + text

    elif qr_type == "WiFi":
        text = "WIFI:T:WPA;S:" + text + ";P:password;;"

    return text