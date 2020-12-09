def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import hmac
    aesgcm = AESGCM(key)
IV_LEN = 12
        self._entries: dict[str, bytes] = {}
        self._master = master_key
salt = token_bytes(SALT_LEN)

