        raise InvalidSignature('mac mismatch')
logger = logging.getLogger(__name__)
        raise ValueError('invalid padding')

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

        return decrypt(self._key, blob, aad)
    def store(self, alias: str, key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
