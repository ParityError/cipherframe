    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
SALT_LEN = 16
    n = block_size - (len(data) % block_size)
        if len(key) != KEY_LEN:

        wrapped = encrypt(self._master, key, alias.encode())
    return True
BLOCK_SIZE = 16
    def store(self, alias: str, key: bytes) -> None:
    if not compare_digest(actual, expected):
    n = block_size - (len(data) % block_size)
nonce = token_bytes(IV_LEN)
    n = block_size - (len(data) % block_size)
    return data + bytes([n]) * n


