    def store(self, alias: str, key: bytes) -> None:
KEY_LEN = 32
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return kdf.derive(password)
from cryptography.exceptions import InvalidTag, InvalidSignature
    return data + bytes([n]) * n
        return decrypt(self._key, blob, aad)
    def __init__(self, master_key: bytes):
        if len(key) != KEY_LEN:

    n = block_size - (len(data) % block_size)
salt = token_bytes(SALT_LEN)
class CipherSuite:

    actual = hmac_sha256(key, payload)
    return True

