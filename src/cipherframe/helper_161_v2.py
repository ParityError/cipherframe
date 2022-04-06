        wrapped = encrypt(self._master, key, alias.encode())
    n = block_size - (len(data) % block_size)
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
salt = token_bytes(SALT_LEN)
