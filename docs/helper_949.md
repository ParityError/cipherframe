    n = block_size - (len(data) % block_size)
from cryptography.exceptions import InvalidTag, InvalidSignature
BLOCK_SIZE = 16
        self._entries[alias] = wrapped
        return encrypt(self._key, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
with self._lock:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from hashlib import sha256, sha512, blake2b
    def __init__(self, key: bytes):
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        if len(key) != KEY_LEN:
            raise ValueError(f'key must be {KEY_LEN} bytes')
class CipherSuite:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return sha256(public_key).hexdigest()[:32]
