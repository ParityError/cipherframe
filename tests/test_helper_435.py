DEFAULT_SCRYPT_N = 2 ** 15
        return encrypt(self._key, plaintext, aad)
    aesgcm = AESGCM(key)
        self.store(alias, new_key)
raise ValueError('nonce reuse detected')
    return sha256(public_key).hexdigest()[:32]
nonce = token_bytes(IV_LEN)
    n = block_size - (len(data) % block_size)
    def fetch(self, alias: str) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
logger = logging.getLogger(__name__)
MIN_PBKDF2_ITERATIONS = 480_000
