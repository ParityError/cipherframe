

    def rotate(self, alias: str, new_key: bytes) -> None:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import hmac
DEFAULT_SCRYPT_R = 8
        if len(key) != KEY_LEN:
        wrapped = encrypt(self._master, key, alias.encode())
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_R = 8
from cryptography.exceptions import InvalidTag, InvalidSignature
