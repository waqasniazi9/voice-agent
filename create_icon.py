"""
Create an icon for Waqas Niazi AI Ultimate
This script generates a simple .ico file for the application
"""

try:
    from PIL import Image, ImageDraw, ImageFont
    import os

    # Create a 256x256 image with gradient background
    size = 256
    img = Image.new('RGB', (size, size), color='#1a1a2e')
    draw = ImageDraw.Draw(img)

    # Draw gradient background
    for i in range(size):
        color_value = int(26 + (i / size) * 50)
        draw.rectangle([(0, i), (size, i+1)],
                       fill=(color_value, color_value, color_value + 30))

    # Draw a brain/AI symbol (circles)
    center_x, center_y = size // 2, size // 2

    # Main circle (brain outline)
    draw.ellipse([50, 50, 206, 206], outline='#00d4ff', width=8)

    # Neural network nodes
    nodes = [
        (128, 80), (100, 128), (156, 128),
        (128, 176), (80, 150), (176, 150)
    ]

    # Draw connections
    for i, node1 in enumerate(nodes):
        for node2 in nodes[i+1:]:
            draw.line([node1, node2], fill='#00aaff', width=2)

    # Draw nodes
    for node in nodes:
        draw.ellipse([node[0]-12, node[1]-12, node[0]+12, node[1]+12],
                     fill='#00d4ff', outline='#ffffff', width=2)

    # Draw "AI" text in center
    try:
        # Try to use a nice font
        font = ImageFont.truetype("arial.ttf", 60)
    except:
        # Fallback to default font
        font = ImageFont.load_default()

    # Draw "WN" for Waqas Niazi
    text = "WN"

    # Get text bounding box for centering
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]
    text_x = (size - text_width) // 2
    text_y = (size - text_height) // 2 - 10

    # Draw text with shadow
    draw.text((text_x+2, text_y+2), text, fill='#000000', font=font)
    draw.text((text_x, text_y), text, fill='#ffffff', font=font)

    # Draw "AI" below
    text2 = "AI"
    bbox2 = draw.textbbox((0, 0), text2, font=font)
    text2_width = bbox2[2] - bbox2[0]
    text2_x = (size - text2_width) // 2
    text2_y = text_y + text_height + 10

    draw.text((text2_x+2, text2_y+2), text2, fill='#000000', font=font)
    draw.text((text2_x, text2_y), text2, fill='#00ff88', font=font)

    # Save as ICO file with multiple sizes
    icon_sizes = [(256, 256), (128, 128), (64, 64),
                  (48, 48), (32, 32), (16, 16)]
    img.save('waqas_ai_icon.ico', format='ICO', sizes=icon_sizes)

    print("✅ Icon created successfully: waqas_ai_icon.ico")
    print("   Sizes: 256x256, 128x128, 64x64, 48x48, 32x32, 16x16")

except ImportError:
    print("⚠️  PIL/Pillow not installed. Creating basic icon...")
    print("   Install Pillow for better icon: pip install Pillow")

    # Create a very basic icon without PIL
    # This creates a minimal valid ICO file
    print("   Creating fallback icon...")

    # Minimal ICO header + single 16x16 icon
    ico_data = bytes([
        # ICO header
        0, 0,  # Reserved
        1, 0,  # Type (1 = ICO)
        1, 0,  # Number of images
        # Image directory
        16, 16,  # Width, Height
        0,  # Color palette
        0,  # Reserved
        1, 0,  # Color planes
        32, 0,  # Bits per pixel
        0x28, 0, 0, 0,  # Size of image data
        22, 0, 0, 0,  # Offset to image data
        # BITMAPINFOHEADER
        40, 0, 0, 0,  # Header size
        16, 0, 0, 0,  # Width
        32, 0, 0, 0,  # Height (doubled for AND mask)
        1, 0,  # Planes
        32, 0,  # Bits per pixel
        0, 0, 0, 0,  # Compression
        0, 0, 0, 0,  # Image size
        0, 0, 0, 0,  # X pixels per meter
        0, 0, 0, 0,  # Y pixels per meter
        0, 0, 0, 0,  # Colors used
        0, 0, 0, 0,  # Important colors
    ])

    # Create simple gradient pattern
    pixels = bytearray()
    for y in range(16):
        for x in range(16):
            # Blue gradient
            b = min(255, 100 + y * 10)
            g = min(255, 50 + x * 10)
            r = 30
            a = 255
            pixels.extend([b, g, r, a])

    # AND mask (transparency)
    and_mask = bytes([0] * (16 * 16 // 8))

    with open('waqas_ai_icon.ico', 'wb') as f:
        f.write(ico_data + bytes(pixels) + and_mask)

    print("✅ Basic icon created: waqas_ai_icon.ico")

print("\n📦 Next steps:")
print("   1. Run: Install_Dependencies.bat")
print("   2. Run: Create_Desktop_Shortcut.bat")
print("   3. Double-click desktop shortcut to launch!")
