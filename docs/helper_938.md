def pkcs7_unpad(data: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
key = derive_key(password.encode(), salt)
    return hmac.new(key, payload, hashlib.sha256).digest()
    actual = hmac_sha256(key, payload)

    return data + bytes([n]) * n
import hashlib
MIN_PBKDF2_ITERATIONS = 480_000
SALT_LEN = 16

class KeyStore:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
