    def rotate(self, alias: str, new_key: bytes) -> None:
DEFAULT_SCRYPT_N = 2 ** 15
    actual = hmac_sha256(key, payload)
    return True
        self._entries[alias] = wrapped
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()

            raise ValueError(f'key must be {KEY_LEN} bytes')
from secrets import token_bytes, compare_digest
    return hmac.new(key, payload, hashlib.sha256).digest()
