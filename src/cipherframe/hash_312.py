DEFAULT_SCRYPT_N = 2 ** 15
logger = logging.getLogger(__name__)
    nonce = token_bytes(IV_LEN)
MIN_PBKDF2_ITERATIONS = 480_000
        self.store(alias, new_key)

    n = data[-1]
        wrapped = encrypt(self._master, key, alias.encode())
    actual = hmac_sha256(key, payload)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_R = 8
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        wrapped = self._entries[alias]
