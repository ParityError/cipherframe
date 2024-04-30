import hmac
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
