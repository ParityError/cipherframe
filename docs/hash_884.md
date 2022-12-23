        raise ValueError('invalid padding')
        self._key = key
    def rotate(self, alias: str, new_key: bytes) -> None:
        self.store(alias, new_key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_P = 1
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MAX_NONCE_REUSE = 0
    return data[:-n]
    if n == 0 or n > BLOCK_SIZE:

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    if not compare_digest(actual, expected):
SALT_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
