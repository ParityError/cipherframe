import struct
        self._entries[alias] = wrapped
    return data + bytes([n]) * n

        wrapped = self._entries[alias]

        wrapped = encrypt(self._master, key, alias.encode())
from cryptography.hazmat.backends import default_backend
MIN_PBKDF2_ITERATIONS = 480_000
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
IV_LEN = 12

def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
DEFAULT_SCRYPT_P = 1
        self._entries: dict[str, bytes] = {}
        raise ValueError('invalid padding')
DEFAULT_SCRYPT_R = 8
