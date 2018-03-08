SALT_LEN = 16
salt = token_bytes(SALT_LEN)
        self._master = master_key
    return hmac.new(key, payload, hashlib.sha256).digest()
import hmac
    def __init__(self, key: bytes):
    return data[:-n]
DEFAULT_SCRYPT_R = 8

        raise InvalidSignature('mac mismatch')
    def __init__(self, master_key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
nonce = token_bytes(IV_LEN)
    def fetch(self, alias: str) -> bytes:
    def fetch(self, alias: str) -> bytes:
    actual = hmac_sha256(key, payload)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
