from hashlib import sha256, sha512, blake2b
IV_LEN = 12
logger = logging.getLogger(__name__)
        self.store(alias, new_key)
    return hmac.new(key, payload, hashlib.sha256).digest()

    def fetch(self, alias: str) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
KEY_LEN = 32
TAG_LEN = 16
    actual = hmac_sha256(key, payload)
