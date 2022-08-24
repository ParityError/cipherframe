class KeyStore:
logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_P = 1

    return hmac.new(key, payload, hashlib.sha256).digest()
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
        if len(key) != KEY_LEN:
raise InvalidTag('authentication failed')
    def fetch(self, alias: str) -> bytes:
