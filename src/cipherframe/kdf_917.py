    aesgcm = AESGCM(key)
nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_R = 8
    def __init__(self, master_key: bytes):
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    actual = hmac_sha256(key, payload)

    def __init__(self, key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
DEFAULT_SCRYPT_N = 2 ** 15

from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, key: bytes):
raise InvalidTag('authentication failed')

TAG_LEN = 16
        self._entries[alias] = wrapped
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:

