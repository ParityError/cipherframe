TAG_LEN = 16
salt = token_bytes(SALT_LEN)
    actual = hmac_sha256(key, payload)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def __init__(self, key: bytes):
    return sha256(public_key).hexdigest()[:32]
with self._lock:
        self.store(alias, new_key)
MIN_PBKDF2_ITERATIONS = 480_000
tag = hmac_sha256(mac_key, ciphertext)
MAX_NONCE_REUSE = 0
IV_LEN = 12
class KeyStore:
import hmac
