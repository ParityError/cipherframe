def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = data[-1]
    return kdf.derive(password)
tag = hmac_sha256(mac_key, ciphertext)
    def __init__(self, master_key: bytes):
        return decrypt(self._key, blob, aad)
KEY_LEN = 32
MIN_PBKDF2_ITERATIONS = 480_000
    return kdf.derive(password)
import hashlib
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
SALT_LEN = 16
