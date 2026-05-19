#!/usr/bin/env python3
import os
from PIL import Image

def resize_image(input_path, output_path, target_width, target_height):
    try:
        img = Image.open(input_path)
        original_width, original_height = img.size

        ratio = max(target_width / original_width, target_height / original_height)
        new_width = int(original_width * ratio)
        new_height = int(original_height * ratio)
        img_resized = img.resize((new_width, new_height), Image.LANCZOS)

        left = (new_width - target_width) / 2
        top = (new_height - target_height) / 2
        right = left + target_width
        bottom = top + target_height

        img_cropped = img_resized.crop((left, top, right, bottom))
        img_cropped.save(output_path)
        print(f"✓ Resized and saved: {output_path}")
        return True
    except Exception as e:
        print(f"✗ Error processing {input_path}: {e}")
        return False

def main():
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    output_dir = os.path.join(desktop, "AppStore_Screenshots")
    os.makedirs(output_dir, exist_ok=True)

    print("📸 App Store Screenshot Resizer")
    print("===============================")

    print("\nPlease place your screenshots on Desktop and enter their filenames:")

    screenshot1 = input("\nScreenshot 1 filename (e.g., IMG_1234.png): ").strip()
    screenshot2 = input("Screenshot 2 filename (e.g., IMG_1235.png): ").strip()
    screenshot3 = input("Screenshot 3 filename (e.g., IMG_1236.png): ").strip()

    targets = [
        (1242, 2688, "screenshot_1242x2688.png"),
        (2688, 1242, "screenshot_2688x1242.png"),
        (1284, 2778, "screenshot_1284x2778.png"),
    ]

    screenshots = [screenshot1, screenshot2, screenshot3]

    count = 0
    for i, screenshot in enumerate(screenshots):
        if screenshot:
            input_path = os.path.join(desktop, screenshot)
            if os.path.exists(input_path):
                target_w, target_h, output_name = targets[i]
                output_path = os.path.join(output_dir, f"{i+1}_{output_name}")
                if resize_image(input_path, output_path, target_w, target_h):
                    count += 1
            else:
                print(f"✗ File not found: {input_path}")

    print(f"\n✅ Done! {count} images saved to: {output_dir}")

if __name__ == "__main__":
    main()
