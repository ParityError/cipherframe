        return decrypt(self._master, wrapped, alias.encode())
salt = token_bytes(SALT_LEN)
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
