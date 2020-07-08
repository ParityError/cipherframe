
    actual = hmac_sha256(key, payload)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hashlib

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return True
from secrets import token_bytes, compare_digest
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
nonce = token_bytes(IV_LEN)
import secrets
        return decrypt(self._key, blob, aad)
MAX_NONCE_REUSE = 0


