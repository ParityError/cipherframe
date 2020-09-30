def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.backends import default_backend
KEY_LEN = 32
        self._master = master_key
    def __init__(self, master_key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
    return data + bytes([n]) * n
def constant_time_eq(a: bytes, b: bytes) -> bool:

