import qrcode
import socket
import os

def get_local_ip():
    try:
        # Create a dummy socket to detect the preferred local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except Exception:
        # Fallback to a common local IP if detection fails, 
        # but 0.0.0.0 or 127.0.0.1 won't work for phone scanning
        return "192.168.29.71" 

def generate_qr(member_id):
    local_ip = get_local_ip()
    port = 8000
    
    qr_data = f"http://{local_ip}:{port}/scan-attendance/{member_id}"
    
    print(f"Generating QR for: {qr_data}")

    # Create QR code with better settings
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(qr_data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    # Ensure directory exists
    if not os.path.exists("qrcodes"):
        os.makedirs("qrcodes")

    file_path = f"qrcodes/member_{member_id}.png"
    img.save(file_path)

    return file_path