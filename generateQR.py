import qrcode
from PIL import Image, ImageDraw, ImageFont
import os

def generate_smart_qr(sku, name, category, location, qty, expiry, supplier, filename):
    # Format: SLQR|SKU|Name|Category|Location|Qty|Expiry|Supplier
    data = f"SLQR|{sku}|{name}|{category}|{location}|{qty}|{expiry}|{supplier}"
    
    # Create QR code
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white").convert('RGB')
    
    # Add text label below QR
    width, height = img.size
    new_img = Image.new('RGB', (width, height + 60), 'white')
    new_img.paste(img, (0, 0))
    
    draw = ImageDraw.Draw(new_img)
    try:
        # Try to use a default font
        font = ImageFont.load_default()
    except:
        font = None
        
    draw.text((width/2, height + 10), f"SKU: {sku}", fill="black", anchor="mm")
    draw.text((width/2, height + 30), f"{name}", fill="black", anchor="mm")
    draw.text((width/2, height + 50), f"Exp: {expiry}", fill="black", anchor="mm")
    
    # Ensure directory exists
    os.makedirs(os.path.dirname(filename), exist_ok=True)
    new_img.save(filename)
    print(f"Generated Smart QR: {filename}")

if __name__ == "__main__":
    # Test data
    generate_smart_qr(
        sku="8992388101015",
        name="Indomie Goreng Complete",
        category="Food & Beverages",
        location="Warehouse A - Rack 1",
        qty="40",
        expiry="2027-12-31",
        supplier="PT Indofood",
        filename="test_data/barcodes/Smart_QR_Indomie.png"
    )
    
    generate_smart_qr(
        sku="8991001010016",
        name="Aqua 600ml Pack",
        category="Food & Beverages",
        location="Showcase Fridge 1",
        qty="24",
        expiry="2026-06-15",
        supplier="Danone",
        filename="test_data/barcodes/Smart_QR_Aqua.png"
    )