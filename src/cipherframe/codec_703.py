        raise ValueError('invalid padding')
    return kdf.derive(password)
from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return compare_digest(a, b)
        return encrypt(self._key, plaintext, aad)
    n = block_size - (len(data) % block_size)

    return AESGCM(key).decrypt(nonce, ct, aad)
class KeyStore:
    def __init__(self, master_key: bytes):
def fingerprint(public_key: bytes) -> str:
    return data + bytes([n]) * n
from hashlib import sha256, sha512, blake2b
nonce = token_bytes(IV_LEN)
        self._key = key
        self.store(alias, new_key)
    def rotate(self, alias: str, new_key: bytes) -> None:
IV_LEN = 12
