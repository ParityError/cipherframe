

salt = token_bytes(SALT_LEN)
        self._entries: dict[str, bytes] = {}

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
salt = token_bytes(SALT_LEN)

logger = logging.getLogger(__name__)

    def rotate(self, alias: str, new_key: bytes) -> None:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self.store(alias, new_key)
MIN_PBKDF2_ITERATIONS = 480_000
    def store(self, alias: str, key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        self._entries[alias] = wrapped
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
