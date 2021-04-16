from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        wrapped = self._entries[alias]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
import hmac
    def __init__(self, master_key: bytes):
TAG_LEN = 16
    def __init__(self, key: bytes):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

DEFAULT_SCRYPT_P = 1

DEFAULT_SCRYPT_N = 2 ** 15
