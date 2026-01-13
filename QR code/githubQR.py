import qrcode
import os

def generate_github_qr():
    # Your GitHub profile URL
    github_url = "https://github.com/Himujjal-Borah"
    
    # Create QR code instance
    qr = qrcode.QRCode(
        version=1,  # Controls the size of the QR Code
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction
        box_size=10,  # Size of each box in pixels
        border=4,  # Border thickness in boxes
    )
    
    # Add data to QR code
    qr.add_data(github_url)
    qr.make(fit=True)
    
    # Create an image from the QR Code instance
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Save the image
    filename = "github_himujjal_borah_qr.png"
    img.save(filename)
    
    print(f"✅ QR Code generated successfully!")
    print(f"📁 Saved as: {filename}")
    print(f"🔗 Your GitHub URL: {github_url}")
    
    # Show the absolute path
    abs_path = os.path.abspath(filename)
    print(f"📂 Full path: {abs_path}")
    
    return filename

# Advanced version with customization options
def generate_custom_github_qr():
    github_url = "https://github.com/Himujjal-Borah"
    
    # Custom QR code with logo in center (optional)
    logo_path = None  # You can add a logo path here if you have one
    
    # Create QR code with customization
    qr = qrcode.QRCode(
        version=None,  # Let the library determine version automatically
        error_correction=qrcode.constants.ERROR_CORRECT_Q,
        box_size=15,
        border=2,
    )
    
    qr.add_data(github_url)
    qr.make(fit=True)
    
    # Create image with custom colors
    img = qr.make_image(fill_color="#24292e", back_color="#ffffff")  # GitHub colors
    
    # Optional: Add logo in center if provided
    if logo_path and os.path.exists(logo_path):
        from PIL import Image
        
        # Open the logo image
        logo = Image.open(logo_path)
        
        # Calculate size for logo (20% of QR code size)
        qr_width, qr_height = img.size
        logo_size = qr_width // 5
        
        # Resize logo
        logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)
        
        # Calculate position to center the logo
        pos = ((qr_width - logo_size) // 2, (qr_height - logo_size) // 2)
        
        # Paste logo on QR code
        img.paste(logo, pos)
    
    # Save the image
    filename = "github_profile_qr.png"
    img.save(filename)
    
    print(f"\n🎨 Custom QR Code generated!")
    print(f"📁 File: {filename}")
    
    return filename

def main():
    print("=" * 50)
    print("GitHub QR Code Generator")
    print("=" * 50)
    print("\nChoose an option:")
    print("1. Generate Simple QR Code")
    print("2. Generate Custom QR Code (with GitHub colors)")
    
    choice = input("\nEnter your choice (1 or 2): ").strip()
    
    if choice == "1":
        generate_github_qr()
    elif choice == "2":
        generate_custom_github_qr()
    else:
        print("Invalid choice! Generating simple QR code by default...")
        generate_github_qr()
    
    # Instructions for use
    print("\n" + "=" * 50)
    print("📱 How to use your QR Code:")
    print("=" * 50)
    print("1. Share the PNG file with others")
    print("2. Print it on your resume/business card")
    print("3. Add it to your email signature")
    print("4. Display it on your website or portfolio")
    print("\nAnyone can scan it with their phone camera to visit your GitHub!")

if __name__ == "__main__":
    main()