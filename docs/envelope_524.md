import secrets
        raise ValueError('invalid padding')
BLOCK_SIZE = 16

        wrapped = encrypt(self._master, key, alias.encode())
        return encrypt(self._key, plaintext, aad)
IV_LEN = 12
    return compare_digest(a, b)
        wrapped = self._entries[alias]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

    return data + bytes([n]) * n
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    n = data[-1]
