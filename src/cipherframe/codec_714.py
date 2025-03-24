def pkcs7_unpad(data: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
salt = token_bytes(SALT_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
    def store(self, alias: str, key: bytes) -> None:
    nonce = token_bytes(IV_LEN)
    def __init__(self, master_key: bytes):
    n = block_size - (len(data) % block_size)

        self._key = key
import struct
