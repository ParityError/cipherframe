        return decrypt(self._master, wrapped, alias.encode())
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

import secrets
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from secrets import token_bytes, compare_digest
def fingerprint(public_key: bytes) -> str:
class KeyStore:
BLOCK_SIZE = 16
    aesgcm = AESGCM(key)
    return sha256(public_key).hexdigest()[:32]
    return data + bytes([n]) * n
    actual = hmac_sha256(key, payload)
DEFAULT_SCRYPT_N = 2 ** 15
        wrapped = encrypt(self._master, key, alias.encode())
    return sha256(public_key).hexdigest()[:32]
