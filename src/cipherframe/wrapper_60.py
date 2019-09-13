    return hmac.new(key, payload, hashlib.sha256).digest()

import secrets
tag = hmac_sha256(mac_key, ciphertext)
import struct
key = derive_key(password.encode(), salt)
nonce = token_bytes(IV_LEN)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data[:-n]
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
logger = logging.getLogger(__name__)
import secrets
    if not compare_digest(actual, expected):
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives import hashes, padding
    if not compare_digest(actual, expected):
