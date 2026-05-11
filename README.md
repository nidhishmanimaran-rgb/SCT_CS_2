# Simple Image Encryption Tool

This tool provides basic image encryption and decryption using pixel manipulation techniques.

## Features

- **XOR Encryption**: Applies XOR operation to each pixel with a given key.
- **Add/Subtract**: Adds or subtracts a value from each pixel (modulo 256).
- **Shuffle**: Randomly shuffles pixel positions based on a seed key.

## Usage

### Prerequisites

- Python 3.6+
- Pillow library

Install dependencies:
```
pip install -r requirements.txt
```

### Command Line

```
python code.py <operation> <input_image> <output_image> <key> <method>
```

- `operation`: `encrypt` or `decrypt`
- `input_image`: Path to input image file
- `output_image`: Path to output image file
- `key`: Integer key for encryption/decryption
- `method`: `xor`, `add`, `subtract`, or `shuffle`

### Examples

Encrypt an image using XOR:
```
python code.py encrypt input.png encrypted.png 123 xor
```

Decrypt the image:
```
python code.py decrypt encrypted.png decrypted.png 123 xor
```

## Notes

- Supported image formats: Any format supported by Pillow (PNG, JPEG, etc.)
- For shuffle method, the same key must be used for encryption and decryption
- Mathematical operations are performed modulo 256 to keep values in 0-255 range

## Troubleshooting

- Ensure the input image exists and is a valid image file
- Use the same key and method for encryption and decryption
- For shuffle, the image dimensions must match between encrypt/decrypt