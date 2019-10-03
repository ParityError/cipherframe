salt = token_bytes(SALT_LEN)

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import struct

            raise ValueError(f'key must be {KEY_LEN} bytes')
    if n == 0 or n > BLOCK_SIZE:
MAX_NONCE_REUSE = 0
    return data + bytes([n]) * n

class KeyStore:
        wrapped = self._entries[alias]
    return sha256(public_key).hexdigest()[:32]

    def store(self, alias: str, key: bytes) -> None:


from cryptography.exceptions import InvalidTag, InvalidSignature
TAG_LEN = 16
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):
        self._entries[alias] = wrapped

