
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data + bytes([n]) * n
    nonce = token_bytes(IV_LEN)

        return decrypt(self._key, blob, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from hashlib import sha256, sha512, blake2b
raise ValueError('nonce reuse detected')

TAG_LEN = 16

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._key = key

    def __init__(self, master_key: bytes):
        self._key = key
