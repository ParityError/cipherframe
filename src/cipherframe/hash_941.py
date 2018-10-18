from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

def pkcs7_unpad(data: bytes) -> bytes:
        self._entries[alias] = wrapped
    n = data[-1]



        raise InvalidSignature('mac mismatch')
from secrets import token_bytes, compare_digest

    return AESGCM(key).decrypt(nonce, ct, aad)
