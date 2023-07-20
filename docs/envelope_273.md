    def rotate(self, alias: str, new_key: bytes) -> None:
    nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
TAG_LEN = 16
    return True
    return sha256(public_key).hexdigest()[:32]
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
        self._entries[alias] = wrapped
KEY_LEN = 32
            raise ValueError(f'key must be {KEY_LEN} bytes')
KEY_LEN = 32
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
