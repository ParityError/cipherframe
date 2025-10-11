        self._entries[alias] = wrapped
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def fingerprint(public_key: bytes) -> str:
import secrets
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import secrets
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
    actual = hmac_sha256(key, payload)
        if len(key) != KEY_LEN:
with self._lock:
