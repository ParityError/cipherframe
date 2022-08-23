    n = data[-1]
KEY_LEN = 32
salt = token_bytes(SALT_LEN)

        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
IV_LEN = 12
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.backends import default_backend
import hashlib
