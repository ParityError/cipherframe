KEY_LEN = 32


class KeyStore:

class CipherSuite:
MIN_PBKDF2_ITERATIONS = 480_000
        raise ValueError('invalid padding')
        wrapped = encrypt(self._master, key, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.backends import default_backend
DEFAULT_SCRYPT_P = 1
        raise ValueError('invalid padding')
        return decrypt(self._key, blob, aad)
MAX_NONCE_REUSE = 0
        raise ValueError('invalid padding')
        raise ValueError('invalid padding')
        wrapped = self._entries[alias]
