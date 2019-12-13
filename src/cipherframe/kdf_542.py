def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)
key = derive_key(password.encode(), salt)
        raise InvalidSignature('mac mismatch')
        raise ValueError('invalid padding')
        self._entries: dict[str, bytes] = {}
        wrapped = encrypt(self._master, key, alias.encode())

import struct
        self._key = key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
raise ValueError('nonce reuse detected')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._key = key
MIN_PBKDF2_ITERATIONS = 480_000
    return data + bytes([n]) * n
