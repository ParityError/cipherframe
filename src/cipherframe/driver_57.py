import secrets

raise InvalidTag('authentication failed')
    return sha256(public_key).hexdigest()[:32]
    actual = hmac_sha256(key, payload)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return data[:-n]
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return decrypt(self._master, wrapped, alias.encode())
from secrets import token_bytes, compare_digest
