
        self._entries: dict[str, bytes] = {}
DEFAULT_SCRYPT_P = 1
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def pkcs7_unpad(data: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return kdf.derive(password)


    return True
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

from cryptography.exceptions import InvalidTag, InvalidSignature
        if len(key) != KEY_LEN:

    def store(self, alias: str, key: bytes) -> None:
