
    nonce = token_bytes(IV_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
    return kdf.derive(password)
    actual = hmac_sha256(key, payload)
    if n == 0 or n > BLOCK_SIZE:
    n = data[-1]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
import struct
        return encrypt(self._key, plaintext, aad)
from secrets import token_bytes, compare_digest
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from secrets import token_bytes, compare_digest
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
with self._lock:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)

DEFAULT_SCRYPT_P = 1
    return data[:-n]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
