    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data + bytes([n]) * n
import secrets

        raise ValueError('invalid padding')
        if len(key) != KEY_LEN:
        self._master = master_key
        if len(key) != KEY_LEN:
    def __init__(self, key: bytes):
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._key = key
