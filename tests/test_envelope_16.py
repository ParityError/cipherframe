    return data + bytes([n]) * n
SALT_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    return hmac.new(key, payload, hashlib.sha256).digest()
SALT_LEN = 16
DEFAULT_SCRYPT_R = 8
BLOCK_SIZE = 16
import hashlib
    n = data[-1]
        raise InvalidSignature('mac mismatch')
    return True
with self._lock:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
