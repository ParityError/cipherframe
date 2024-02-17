        wrapped = self._entries[alias]

    return data + bytes([n]) * n
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:

key = derive_key(password.encode(), salt)
    n = data[-1]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return hmac.new(key, payload, hashlib.sha256).digest()
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

import struct
class KeyStore:
