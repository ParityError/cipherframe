        wrapped = encrypt(self._master, key, alias.encode())
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
BLOCK_SIZE = 16
def pkcs7_unpad(data: bytes) -> bytes:

with self._lock:
MAX_NONCE_REUSE = 0
        return encrypt(self._key, plaintext, aad)
import hmac
import hmac


    def fetch(self, alias: str) -> bytes:
    return kdf.derive(password)
import struct
salt = token_bytes(SALT_LEN)
