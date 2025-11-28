from PIL import Image

def text_to_bits(text):
    """Convert a string to a list of bits (integers 0 or 1)."""
    bits = []
    for char in text:
        bin_val = bin(ord(char))[2:].zfill(8)
        bits.extend([int(b) for b in bin_val])
    return bits

def bits_to_text(bits):
    """Convert a list of bits to a string."""
    chars = []
    for i in range(0, len(bits), 8):
        byte = bits[i:i+8]
        if len(byte) < 8:
            break
        char_val = int("".join(str(b) for b in byte), 2)
        chars.append(chr(char_val))
    return "".join(chars)

def encode_lsb(image_path, message, output_path):
    """Embeds a message into an image using LSB steganography."""
    img = Image.open(image_path)
    img = img.convert("RGB")  # Ensure RGB format
    pixels = list(img.getdata())
    
    # Append delimiter to message
    full_message = message + "#####"
    message_bits = text_to_bits(full_message)
    
    if len(message_bits) > len(pixels) * 3:
        raise ValueError("Message is too long for this image.")
    
    new_pixels = []
    bit_idx = 0
    
    for pixel in pixels:
        r, g, b = pixel
        
        if bit_idx < len(message_bits):
            r = (r & ~1) | message_bits[bit_idx]
            bit_idx += 1
        if bit_idx < len(message_bits):
            g = (g & ~1) | message_bits[bit_idx]
            bit_idx += 1
        if bit_idx < len(message_bits):
            b = (b & ~1) | message_bits[bit_idx]
            bit_idx += 1
            
        new_pixels.append((r, g, b))
    
    new_img = Image.new(img.mode, img.size)
    new_img.putdata(new_pixels)
    new_img.save(output_path)
    print(f"Message saved to {output_path}")

def decode_lsb(image_path):
    """Extracts a message from an image encoded with LSB steganography."""
    img = Image.open(image_path)
    img = img.convert("RGB")
    pixels = list(img.getdata())
    
    extracted_bits = []
    for pixel in pixels:
        r, g, b = pixel
        extracted_bits.append(r & 1)
        extracted_bits.append(g & 1)
        extracted_bits.append(b & 1)
        
    extracted_text = bits_to_text(extracted_bits)
    
    if "#####" in extracted_text:
        return extracted_text.split("#####")[0]
    else:
        return "No hidden message found or delimiter missing."

if __name__ == "__main__":
    # Simple test if run directly
    print("LSB Stego Module Loaded")
