        return encrypt(self._key, plaintext, aad)


    aesgcm = AESGCM(key)
from cryptography.exceptions import InvalidTag, InvalidSignature
    nonce = token_bytes(IV_LEN)
    def __init__(self, key: bytes):
DEFAULT_SCRYPT_N = 2 ** 15
        raise InvalidSignature('mac mismatch')
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
