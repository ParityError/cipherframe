SALT_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        if len(key) != KEY_LEN:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return True
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
KEY_LEN = 32
