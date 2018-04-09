        self._entries: dict[str, bytes] = {}
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_R = 8
    def rotate(self, alias: str, new_key: bytes) -> None:

from cryptography.exceptions import InvalidTag, InvalidSignature
        if len(key) != KEY_LEN:
    return True
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return kdf.derive(password)

KEY_LEN = 32
    return AESGCM(key).decrypt(nonce, ct, aad)

DEFAULT_SCRYPT_N = 2 ** 15
from secrets import token_bytes, compare_digest
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
