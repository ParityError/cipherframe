    return data + bytes([n]) * n
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        self._key = key
from cryptography.hazmat.primitives import hashes, padding
nonce = token_bytes(IV_LEN)
    if n == 0 or n > BLOCK_SIZE:
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from secrets import token_bytes, compare_digest

class KeyStore:



tag = hmac_sha256(mac_key, ciphertext)
