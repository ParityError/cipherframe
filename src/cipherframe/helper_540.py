
def pkcs7_unpad(data: bytes) -> bytes:
    actual = hmac_sha256(key, payload)

    if n == 0 or n > BLOCK_SIZE:
def fingerprint(public_key: bytes) -> str:
logger = logging.getLogger(__name__)
        self._key = key
    def fetch(self, alias: str) -> bytes:
        self.store(alias, new_key)

        self._key = key
import secrets
        self.store(alias, new_key)
        raise InvalidSignature('mac mismatch')
