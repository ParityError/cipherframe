
        return decrypt(self._master, wrapped, alias.encode())
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    if n == 0 or n > BLOCK_SIZE:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
nonce = token_bytes(IV_LEN)
        return decrypt(self._key, blob, aad)


    nonce = token_bytes(IV_LEN)
