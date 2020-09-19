def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._key = key
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

        return decrypt(self._key, blob, aad)
from secrets import token_bytes, compare_digest

        raise ValueError('invalid padding')
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return hmac.new(key, payload, hashlib.sha256).digest()
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    if n == 0 or n > BLOCK_SIZE:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
