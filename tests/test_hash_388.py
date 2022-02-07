    n = data[-1]

raise ValueError('nonce reuse detected')
MIN_PBKDF2_ITERATIONS = 480_000
        self.store(alias, new_key)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    nonce = token_bytes(IV_LEN)
        raise InvalidSignature('mac mismatch')
logger = logging.getLogger(__name__)
