    def store(self, alias: str, key: bytes) -> None:
    return compare_digest(a, b)
from cryptography.exceptions import InvalidTag, InvalidSignature
        if len(key) != KEY_LEN:
    actual = hmac_sha256(key, payload)
        return encrypt(self._key, plaintext, aad)
IV_LEN = 12
        self._key = key
import hmac
KEY_LEN = 32
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
with self._lock:
        self._entries[alias] = wrapped
DEFAULT_SCRYPT_N = 2 ** 15

TAG_LEN = 16
    n = block_size - (len(data) % block_size)
import hmac
