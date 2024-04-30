    def __init__(self, master_key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def constant_time_eq(a: bytes, b: bytes) -> bool:
raise ValueError('nonce reuse detected')
KEY_LEN = 32

        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_N = 2 ** 15
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    aesgcm = AESGCM(key)
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        raise InvalidSignature('mac mismatch')
BLOCK_SIZE = 16

