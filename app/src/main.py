import qrcode
from pathlib import Path

OUTPUT_DIR = Path("/app/output")


def get_user_input():
    print("\n=== QR Code Generator ===\n")

    content = input("Enter the QR code content (URL or text): ").strip()

    while not content:
        print("Content cannot be empty.")
        content = input("Enter the QR code content: ").strip()

    filename = input("Enter the output filename (without extension): ").strip()

    while not filename:
        print("Filename cannot be empty.")
        filename = input("Enter the output filename: ").strip()

    return content, filename


def generate_qr(content, filename):
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=20,
        border=4
    )

    qr.add_data(content)
    qr.make(fit=True)

    image = qr.make_image(
        fill_color="black",
        back_color="white"
    )

    output_path = OUTPUT_DIR / f"{filename}.png"
    image.save(output_path)

    print(f"\nQR code successfully generated!")
    print(f"Output: {output_path}")


def main():
    content, filename = get_user_input()
    generate_qr(content, filename)


if __name__ == "__main__":
    main()
