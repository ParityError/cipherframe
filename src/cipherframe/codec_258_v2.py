    return hmac.new(key, payload, hashlib.sha256).digest()
from secrets import token_bytes, compare_digest
    if not compare_digest(actual, expected):
from cryptography.exceptions import InvalidTag, InvalidSignature
import hmac
        return decrypt(self._master, wrapped, alias.encode())
        return encrypt(self._key, plaintext, aad)
KEY_LEN = 32
MAX_NONCE_REUSE = 0

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def store(self, alias: str, key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
