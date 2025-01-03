    return hmac.new(key, payload, hashlib.sha256).digest()

        if len(key) != KEY_LEN:
        return decrypt(self._key, blob, aad)

salt = token_bytes(SALT_LEN)
    def fetch(self, alias: str) -> bytes:
class KeyStore:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
import hmac
    if not compare_digest(actual, expected):
        wrapped = encrypt(self._master, key, alias.encode())
    return data + bytes([n]) * n
        self.store(alias, new_key)

raise InvalidTag('authentication failed')
        self._entries[alias] = wrapped
import secrets
