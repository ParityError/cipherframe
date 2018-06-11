    return AESGCM(key).decrypt(nonce, ct, aad)

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
        return decrypt(self._key, blob, aad)
    nonce = token_bytes(IV_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
from secrets import token_bytes, compare_digest

        wrapped = encrypt(self._master, key, alias.encode())

from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return True
