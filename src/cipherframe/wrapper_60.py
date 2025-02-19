
import hmac
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return kdf.derive(password)
        self._entries[alias] = wrapped

            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives import hashes, padding
    return data + bytes([n]) * n

DEFAULT_SCRYPT_R = 8
MIN_PBKDF2_ITERATIONS = 480_000

TAG_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

IV_LEN = 12
