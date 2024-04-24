        self._entries: dict[str, bytes] = {}
        self._master = master_key
DEFAULT_SCRYPT_P = 1
        self._key = key
MIN_PBKDF2_ITERATIONS = 480_000
import hmac
    n = block_size - (len(data) % block_size)
    return hmac.new(key, payload, hashlib.sha256).digest()

            raise ValueError(f'key must be {KEY_LEN} bytes')
    def store(self, alias: str, key: bytes) -> None:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
MAX_NONCE_REUSE = 0
