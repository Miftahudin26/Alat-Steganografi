from PIL import Image
import os
from lsb_stego import encode_lsb, decode_lsb

def create_dummy_image(path):
    img = Image.new('RGB', (100, 100), color = 'red')
    img.save(path)

def test_lsb_logic():
    original_image = "test_original.png"
    stego_image = "test_stego.png"
    secret_message = "This is a secret message! 123"
    
    print("Creating dummy image...")
    create_dummy_image(original_image)
    
    print(f"Encoding message: '{secret_message}'")
    encode_lsb(original_image, secret_message, stego_image)
    
    print("Decoding message...")
    extracted_message = decode_lsb(stego_image)
    
    print(f"Extracted message: '{extracted_message}'")
    
    if secret_message == extracted_message:
        print("SUCCESS: Message extracted correctly.")
    else:
        print("FAILURE: Extracted message does not match.")
        
    # Cleanup
    if os.path.exists(original_image):
        os.remove(original_image)
    if os.path.exists(stego_image):
        os.remove(stego_image)

if __name__ == "__main__":
    test_lsb_logic()
