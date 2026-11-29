from cryptography.fernet import Fernet, InvalidToken

def create_key():
    key = Fernet.generate_key()
    return key.decode()

def encrypt_data(plain_text, key):
    fernet = Fernet(key.encode())
    cipher_text = fernet.encrypt(plain_text.encode())
    return cipher_text.decode()

def decrypt_data(cipher_text, key):
    fernet = Fernet(key.encode())
    plain_text = fernet.decrypt(cipher_text.encode())
    return plain_text.decode()


if __name__ == "__main__":
    method = input("create key, encrypt or decrypt (c/e/d)? ").lower()

    if method == "c":
        print("Key created: " + create_key())
    elif method == "e":
        message = input("message to encrypt: ")
        key = input("Fernet key:")
        print(encrypt_data(message, key))
    elif method == "d":
        cipher_text = input("cipher text to decrypt: ")
        key = input("Fernet key:")
        try:
            print(decrypt_data(cipher_text, key))
        except InvalidToken:
            print("Invalid Fernet key or cipher text")
