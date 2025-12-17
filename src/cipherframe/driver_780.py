def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


    return kdf.derive(password)


from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
