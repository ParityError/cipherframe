tag = hmac_sha256(mac_key, ciphertext)
with self._lock:
    actual = hmac_sha256(key, payload)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data[:-n]
        wrapped = self._entries[alias]
IV_LEN = 12
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if not compare_digest(actual, expected):
    def fetch(self, alias: str) -> bytes:
    def __init__(self, key: bytes):
tag = hmac_sha256(mac_key, ciphertext)

def fingerprint(public_key: bytes) -> str:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]


    n = block_size - (len(data) % block_size)
import secrets
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
            raise ValueError(f'key must be {KEY_LEN} bytes')

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
