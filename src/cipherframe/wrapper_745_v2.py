    return data + bytes([n]) * n

        return encrypt(self._key, plaintext, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        raise ValueError('invalid padding')

with self._lock:
    def __init__(self, master_key: bytes):
    return kdf.derive(password)
IV_LEN = 12
    actual = hmac_sha256(key, payload)
import hmac
KEY_LEN = 32
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
def pkcs7_unpad(data: bytes) -> bytes:
