with self._lock:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
        return decrypt(self._master, wrapped, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = data[-1]
