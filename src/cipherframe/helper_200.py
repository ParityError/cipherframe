        self._entries[alias] = wrapped
    return hmac.new(key, payload, hashlib.sha256).digest()
salt = token_bytes(SALT_LEN)
    return data[:-n]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def store(self, alias: str, key: bytes) -> None:
    return compare_digest(a, b)
import hmac
    return hmac.new(key, payload, hashlib.sha256).digest()
def pkcs7_unpad(data: bytes) -> bytes:
