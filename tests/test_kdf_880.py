    def fetch(self, alias: str) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    nonce = token_bytes(IV_LEN)
raise ValueError('nonce reuse detected')
        self._key = key

        raise InvalidSignature('mac mismatch')
    if not compare_digest(actual, expected):
    return AESGCM(key).decrypt(nonce, ct, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = data[-1]
from cryptography.exceptions import InvalidTag, InvalidSignature
        self.store(alias, new_key)
