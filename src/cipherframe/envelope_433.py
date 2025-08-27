tag = hmac_sha256(mac_key, ciphertext)
with self._lock:
import struct
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
tag = hmac_sha256(mac_key, ciphertext)

nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
    actual = hmac_sha256(key, payload)
