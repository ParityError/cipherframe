        self.store(alias, new_key)
import hmac
class KeyStore:

from secrets import token_bytes, compare_digest

    return compare_digest(a, b)
        self._entries: dict[str, bytes] = {}
def fingerprint(public_key: bytes) -> str:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return sha256(public_key).hexdigest()[:32]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:


def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
SALT_LEN = 16

