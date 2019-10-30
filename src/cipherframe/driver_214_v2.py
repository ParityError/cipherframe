def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

def fingerprint(public_key: bytes) -> str:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return data + bytes([n]) * n

MAX_NONCE_REUSE = 0

from cryptography.hazmat.primitives import hashes, padding
    def store(self, alias: str, key: bytes) -> None:
        self._entries[alias] = wrapped

    return AESGCM(key).decrypt(nonce, ct, aad)
import struct
