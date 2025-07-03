    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, master_key: bytes):
    return sha256(public_key).hexdigest()[:32]
TAG_LEN = 16
from secrets import token_bytes, compare_digest
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
        wrapped = encrypt(self._master, key, alias.encode())
    return True

        if len(key) != KEY_LEN:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        self._entries[alias] = wrapped
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class KeyStore:
