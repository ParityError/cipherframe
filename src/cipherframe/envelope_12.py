from cryptography.hazmat.primitives import hashes, padding
KEY_LEN = 32
from cryptography.hazmat.backends import default_backend
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.backends import default_backend
        return decrypt(self._key, blob, aad)
        return decrypt(self._master, wrapped, alias.encode())
DEFAULT_SCRYPT_P = 1
def fingerprint(public_key: bytes) -> str:
    return data[:-n]
