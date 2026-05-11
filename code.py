from PIL import Image
import random
import argparse
import sys
import os


def encrypt_image(image_path, key, operation):
    if not os.path.isfile(image_path):
        raise FileNotFoundError(f"Input image not found: {image_path}")

    img = Image.open(image_path)
    if img.mode != 'RGB':
        img = img.convert('RGB')  # Ensure RGB mode
    pixels = list(img.getdata())

    if operation == 'xor':
        encrypted_pixels = [(p[0] ^ key, p[1] ^ key, p[2] ^ key) for p in pixels]
    elif operation == 'add':
        encrypted_pixels = [((p[0] + key) % 256, (p[1] + key) % 256, (p[2] + key) % 256) for p in pixels]
    elif operation == 'subtract':
        encrypted_pixels = [((p[0] - key) % 256, (p[1] - key) % 256, (p[2] - key) % 256) for p in pixels]
    elif operation == 'shuffle':
        random.seed(key)
        random.shuffle(pixels)
        encrypted_pixels = pixels
    else:
        raise ValueError("Invalid operation")

    encrypted_img = Image.new(img.mode, img.size)
    encrypted_img.putdata(encrypted_pixels)
    return encrypted_img


def decrypt_image(image_path, key, operation):
    if not os.path.isfile(image_path):
        raise FileNotFoundError(f"Input image not found: {image_path}")

    img = Image.open(image_path)
    if img.mode != 'RGB':
        img = img.convert('RGB')  # Ensure RGB mode
    pixels = list(img.getdata())

    if operation == 'xor':
        decrypted_pixels = [(p[0] ^ key, p[1] ^ key, p[2] ^ key) for p in pixels]
    elif operation == 'add':
        decrypted_pixels = [((p[0] - key) % 256, (p[1] - key) % 256, (p[2] - key) % 256) for p in pixels]
    elif operation == 'subtract':
        decrypted_pixels = [((p[0] + key) % 256, (p[1] + key) % 256, (p[2] + key) % 256) for p in pixels]
    elif operation == 'shuffle':
        positions = list(range(len(pixels)))
        random.seed(key)
        random.shuffle(positions)
        reverse_positions = [0] * len(pixels)
        for original_index, shuffled_index in enumerate(positions):
            reverse_positions[shuffled_index] = original_index
        decrypted_pixels = [pixels[reverse_positions[i]] for i in range(len(pixels))]
    else:
        raise ValueError("Invalid operation")

    decrypted_img = Image.new(img.mode, img.size)
    decrypted_img.putdata(decrypted_pixels)
    return decrypted_img


def interactive_mode():
    print('Simple Image Encryption Tool (Interactive Mode)')
    print('Enter "quit" at any prompt to exit.')
    while True:
        operation = input('Choose operation (encrypt/decrypt): ').strip().lower()
        if operation in ('quit', 'q', 'exit'):
            print('Exiting.')
            break
        if operation not in ('encrypt', 'decrypt'):
            print('Invalid operation. Choose encrypt or decrypt.')
            continue

        input_image = input('Enter input image path: ').strip()
        if input_image.lower() in ('quit', 'q', 'exit'):
            print('Exiting.')
            break

        output_image = input('Enter output image path: ').strip()
        if output_image.lower() in ('quit', 'q', 'exit'):
            print('Exiting.')
            break

        key_text = input('Enter encryption key (integer): ').strip()
        if key_text.lower() in ('quit', 'q', 'exit'):
            print('Exiting.')
            break
        try:
            key = int(key_text)
        except ValueError:
            print('Invalid key. Please enter an integer.')
            continue

        method = input('Choose method (xor/add/subtract/shuffle): ').strip().lower()
        if method in ('quit', 'q', 'exit'):
            print('Exiting.')
            break
        if method not in ('xor', 'add', 'subtract', 'shuffle'):
            print('Invalid method. Choose xor, add, subtract, or shuffle.')
            continue

        try:
            if operation == 'encrypt':
                img = encrypt_image(input_image, key, method)
            else:
                img = decrypt_image(input_image, key, method)
            img.save(output_image)
            print(f'Image {operation}ed successfully. Saved to {output_image}\n')
        except Exception as e:
            print(f'Error: {e}\n')


def main():
    if len(sys.argv) == 1:
        interactive_mode()
        return

    parser = argparse.ArgumentParser(description='Simple Image Encryption Tool using Pixel Manipulation')
    parser.add_argument('operation', choices=['encrypt', 'decrypt'], help='Operation to perform')
    parser.add_argument('input_image', help='Path to input image')
    parser.add_argument('output_image', help='Path to output image')
    parser.add_argument('key', type=int, help='Encryption key (integer)')
    parser.add_argument('method', choices=['xor', 'add', 'subtract', 'shuffle'],
                        help='Encryption method: xor (XOR with key), add (add key), subtract (subtract key), shuffle (shuffle pixels)')

    args = parser.parse_args()

    try:
        if args.operation == 'encrypt':
            img = encrypt_image(args.input_image, args.key, args.method)
        else:
            img = decrypt_image(args.input_image, args.key, args.method)
        img.save(args.output_image)
        print(f"Image {args.operation}ed successfully. Saved to {args.output_image}")
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()