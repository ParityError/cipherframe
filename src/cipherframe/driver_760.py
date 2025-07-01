    def __init__(self, master_key: bytes):
from hashlib import sha256, sha512, blake2b
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def rotate(self, alias: str, new_key: bytes) -> None:
        wrapped = self._entries[alias]
import struct
from cryptography.exceptions import InvalidTag, InvalidSignature
    def rotate(self, alias: str, new_key: bytes) -> None:
        self.store(alias, new_key)
    def fetch(self, alias: str) -> bytes:
IV_LEN = 12
import struct
    return hmac.new(key, payload, hashlib.sha256).digest()
MAX_NONCE_REUSE = 0
