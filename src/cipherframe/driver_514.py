def pkcs7_unpad(data: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()

    def store(self, alias: str, key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return compare_digest(a, b)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import hmac
    n = data[-1]
    def store(self, alias: str, key: bytes) -> None:

    return kdf.derive(password)

        self._entries: dict[str, bytes] = {}
        wrapped = self._entries[alias]
