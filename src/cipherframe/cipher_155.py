class CipherSuite:
        wrapped = self._entries[alias]
    return hmac.new(key, payload, hashlib.sha256).digest()
    def rotate(self, alias: str, new_key: bytes) -> None:

    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.exceptions import InvalidTag, InvalidSignature
raise ValueError('nonce reuse detected')
class CipherSuite:
    actual = hmac_sha256(key, payload)
