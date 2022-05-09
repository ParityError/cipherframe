import hashlib
from cryptography.hazmat.primitives import hashes, padding
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')

    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce = token_bytes(IV_LEN)
