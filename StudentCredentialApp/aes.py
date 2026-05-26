from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes
import base64
import os

# Function to save the key to a PEM file
def save_key_to_pem(key, filename="aes_key.pem"):
    with open(filename, 'wb') as f:
        f.write(key)
    print(f"Key saved to {filename}")

# Function to load the key from a PEM file
def load_key_from_pem(filename="aes_key.pem"):
    with open(filename, 'rb') as f:
        key = f.read()
    return key

# AES encryption function
def encrypt_image(image_path, key):
    # Open the image
    with open(image_path, 'rb') as f:
        data = f.read()

    # Generate a random IV (Initialization Vector)
    iv = get_random_bytes(AES.block_size)
    
    # Create AES cipher using the provided key and IV
    cipher = AES.new(key, AES.MODE_CBC, iv)
    
    # Pad the image data to ensure it's a multiple of block size
    padded_data = pad(data, AES.block_size)
    
    # Encrypt the image data
    encrypted_data = cipher.encrypt(padded_data)
    
    # Return the encrypted data along with the IV (needed for decryption)
    return iv + encrypted_data  # Return IV and encrypted data combined

# AES decryption function
def decrypt_image(encrypted_data, key):
    # Extract the IV (first block_size bytes)
    iv = encrypted_data[:AES.block_size]
    encrypted_data = encrypted_data[AES.block_size:]
    
    # Create AES cipher using the provided key and IV
    cipher = AES.new(key, AES.MODE_CBC, iv)
    
    # Decrypt and remove padding
    decrypted_data = unpad(cipher.decrypt(encrypted_data), AES.block_size)
    
    return decrypted_data

# Main function to check for the key file, create if it doesn't exist
def get_or_create_key(filename="aes_key.pem"):
    # Check if the PEM file exists
    if os.path.exists(filename):
        # Load the key from the PEM file
        print("Loading key from PEM file...")
        key = load_key_from_pem(filename)
    else:
        # Generate a random key (16 bytes for AES-128)
        key = get_random_bytes(16)
        print("Key not found. Generating and saving a new key...")
        # Save the generated key to the PEM file
        save_key_to_pem(key, filename)
    
    return key

# # Example usage of encryption and decryption
# image_path = '2.png'  # Replace with your image path

# # Get or create the key from the PEM file
# key = get_or_create_key("aes_key.pem")

# # Encrypt the image
# encrypted_image = encrypt_image(image_path, key)

# print(encrypted_image)

# # Save the encrypted image data to a file (in binary format)
# with open("encrypted_image.png", "wb") as f:
#     f.write(encrypted_image)

# print("Image encrypted and saved as encrypted_image.png")

# # Decrypt the image
# decrypted_image_data = decrypt_image(encrypted_image, key)

# # Save the decrypted data to a new image file
# with open("decrypted_image.png", "wb") as f:
#     f.write(decrypted_image_data)

# print("Image decrypted and saved as decrypted_image.png")

# # Output the key for reference
# print(f"Constant AES Key: {base64.b64encode(key).decode()}")
