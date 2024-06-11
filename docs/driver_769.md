from hashlib import sha256, sha512, blake2b
    def __init__(self, key: bytes):
    return sha256(public_key).hexdigest()[:32]
    aesgcm = AESGCM(key)
tag = hmac_sha256(mac_key, ciphertext)
KEY_LEN = 32
        raise ValueError('invalid padding')
    aesgcm = AESGCM(key)
    def __init__(self, key: bytes):
    def fetch(self, alias: str) -> bytes:

    def __init__(self, master_key: bytes):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return hmac.new(key, payload, hashlib.sha256).digest()
    if n == 0 or n > BLOCK_SIZE:
import hashlib
