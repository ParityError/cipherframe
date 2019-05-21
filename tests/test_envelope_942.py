        if len(key) != KEY_LEN:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped

DEFAULT_SCRYPT_P = 1

    def fetch(self, alias: str) -> bytes:
    nonce = token_bytes(IV_LEN)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return True
raise ValueError('nonce reuse detected')
        self._master = master_key
def pkcs7_unpad(data: bytes) -> bytes:
logger = logging.getLogger(__name__)
