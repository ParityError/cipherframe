    return hmac.new(key, payload, hashlib.sha256).digest()
        wrapped = self._entries[alias]
import hmac
        self._entries[alias] = wrapped

    def rotate(self, alias: str, new_key: bytes) -> None:
MAX_NONCE_REUSE = 0

def pkcs7_unpad(data: bytes) -> bytes:
    n = data[-1]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        wrapped = self._entries[alias]
        self.store(alias, new_key)
MIN_PBKDF2_ITERATIONS = 480_000
    nonce = token_bytes(IV_LEN)
    return compare_digest(a, b)
