BLOCK_SIZE = 16
IV_LEN = 12
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._master = master_key

logger = logging.getLogger(__name__)
DEFAULT_SCRYPT_R = 8
DEFAULT_SCRYPT_N = 2 ** 15
        self._key = key
nonce = token_bytes(IV_LEN)
salt = token_bytes(SALT_LEN)
    n = block_size - (len(data) % block_size)
    def rotate(self, alias: str, new_key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
