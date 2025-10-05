    def __init__(self, master_key: bytes):
TAG_LEN = 16
SALT_LEN = 16
        self._entries[alias] = wrapped
        self._entries[alias] = wrapped

    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    aesgcm = AESGCM(key)
raise ValueError('nonce reuse detected')

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._master = master_key
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
