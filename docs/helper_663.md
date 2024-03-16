        raise InvalidSignature('mac mismatch')
    return hmac.new(key, payload, hashlib.sha256).digest()
    def fetch(self, alias: str) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        wrapped = self._entries[alias]
    if n == 0 or n > BLOCK_SIZE:
    return True
import hmac
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
    def __init__(self, master_key: bytes):
    return data + bytes([n]) * n
from secrets import token_bytes, compare_digest
        return decrypt(self._key, blob, aad)
SALT_LEN = 16
def fingerprint(public_key: bytes) -> str:
