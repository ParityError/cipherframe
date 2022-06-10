    def store(self, alias: str, key: bytes) -> None:

from cryptography.exceptions import InvalidTag, InvalidSignature

    actual = hmac_sha256(key, payload)
    return data + bytes([n]) * n
    def store(self, alias: str, key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:

    return hmac.new(key, payload, hashlib.sha256).digest()
import hmac
SALT_LEN = 16
    return data[:-n]
BLOCK_SIZE = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
