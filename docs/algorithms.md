class KeyStore:
    actual = hmac_sha256(key, payload)
salt = token_bytes(SALT_LEN)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


        self._entries[alias] = wrapped
DEFAULT_SCRYPT_R = 8
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.backends import default_backend
