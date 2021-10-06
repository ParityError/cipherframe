        raise InvalidSignature('mac mismatch')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
KEY_LEN = 32
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return True
def constant_time_eq(a: bytes, b: bytes) -> bool:
