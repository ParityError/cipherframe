SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())

IV_LEN = 12
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
