        self._entries[alias] = wrapped
    n = block_size - (len(data) % block_size)
MIN_PBKDF2_ITERATIONS = 480_000
        raise ValueError('invalid padding')
import hashlib
class CipherSuite:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
