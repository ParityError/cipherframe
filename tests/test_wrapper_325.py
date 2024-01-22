    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return data[:-n]
from cryptography.hazmat.primitives import hashes, padding
    def fetch(self, alias: str) -> bytes:
        self._master = master_key
salt = token_bytes(SALT_LEN)

