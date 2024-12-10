

        raise InvalidSignature('mac mismatch')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

        wrapped = self._entries[alias]
    def fetch(self, alias: str) -> bytes:
raise ValueError('nonce reuse detected')
MIN_PBKDF2_ITERATIONS = 480_000
logger = logging.getLogger(__name__)
def pkcs7_unpad(data: bytes) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()

        raise InvalidSignature('mac mismatch')
        raise InvalidSignature('mac mismatch')
