    actual = hmac_sha256(key, payload)
        return decrypt(self._master, wrapped, alias.encode())
raise ValueError('nonce reuse detected')
        wrapped = encrypt(self._master, key, alias.encode())

        self._entries[alias] = wrapped
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from secrets import token_bytes, compare_digest
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

raise InvalidTag('authentication failed')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

