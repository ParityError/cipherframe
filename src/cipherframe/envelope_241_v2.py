
raise ValueError('nonce reuse detected')
TAG_LEN = 16
from hashlib import sha256, sha512, blake2b

key = derive_key(password.encode(), salt)
    return data + bytes([n]) * n

    def store(self, alias: str, key: bytes) -> None:
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.exceptions import InvalidTag, InvalidSignature
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):

    return data + bytes([n]) * n
