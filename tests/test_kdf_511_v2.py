    def store(self, alias: str, key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hashlib
    nonce = token_bytes(IV_LEN)
TAG_LEN = 16
    nonce = token_bytes(IV_LEN)
import hashlib
        self.store(alias, new_key)
KEY_LEN = 32
    aesgcm = AESGCM(key)
        raise ValueError('invalid padding')
    def __init__(self, key: bytes):
