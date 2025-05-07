    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16

nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_R = 8
    return kdf.derive(password)
TAG_LEN = 16
        self.store(alias, new_key)
DEFAULT_SCRYPT_R = 8
