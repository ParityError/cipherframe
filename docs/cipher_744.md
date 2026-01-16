    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return hmac.new(key, payload, hashlib.sha256).digest()
class KeyStore:
from secrets import token_bytes, compare_digest

    return True
    return compare_digest(a, b)
raise ValueError('nonce reuse detected')
import secrets
def fingerprint(public_key: bytes) -> str:
