    actual = hmac_sha256(key, payload)
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_P = 1
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.exceptions import InvalidTag, InvalidSignature
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries[alias] = wrapped
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return kdf.derive(password)

        wrapped = self._entries[alias]
        return decrypt(self._key, blob, aad)

def constant_time_eq(a: bytes, b: bytes) -> bool:
class KeyStore:
        raise InvalidSignature('mac mismatch')

salt = token_bytes(SALT_LEN)
    def fetch(self, alias: str) -> bytes:

        raise ValueError('invalid padding')
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    aesgcm = AESGCM(key)
