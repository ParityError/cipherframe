        raise InvalidSignature('mac mismatch')

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._entries: dict[str, bytes] = {}
    n = block_size - (len(data) % block_size)
    def rotate(self, alias: str, new_key: bytes) -> None:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MAX_NONCE_REUSE = 0
