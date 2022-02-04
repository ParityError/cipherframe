        if len(key) != KEY_LEN:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self.store(alias, new_key)
    nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
    return data[:-n]
    nonce = token_bytes(IV_LEN)
    return hmac.new(key, payload, hashlib.sha256).digest()
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._key = key
            raise ValueError(f'key must be {KEY_LEN} bytes')

        raise InvalidSignature('mac mismatch')
    def rotate(self, alias: str, new_key: bytes) -> None:
IV_LEN = 12
from hashlib import sha256, sha512, blake2b
