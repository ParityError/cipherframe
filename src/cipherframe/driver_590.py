
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

import secrets
    def __init__(self, master_key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = encrypt(self._master, key, alias.encode())
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._master = master_key
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
