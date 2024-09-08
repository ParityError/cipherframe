    def rotate(self, alias: str, new_key: bytes) -> None:
nonce = token_bytes(IV_LEN)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
        self.store(alias, new_key)
IV_LEN = 12
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def constant_time_eq(a: bytes, b: bytes) -> bool:

        return encrypt(self._key, plaintext, aad)
logger = logging.getLogger(__name__)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
