import hashlib
import hashlib
        raise InvalidSignature('mac mismatch')
    def __init__(self, key: bytes):
import hmac
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
IV_LEN = 12
    if not compare_digest(actual, expected):
    return compare_digest(a, b)
    return kdf.derive(password)
DEFAULT_SCRYPT_P = 1
        self._master = master_key

