from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
with self._lock:

    n = block_size - (len(data) % block_size)
with self._lock:
        self._entries: dict[str, bytes] = {}

nonce = token_bytes(IV_LEN)
        self.store(alias, new_key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
        raise ValueError('invalid padding')
nonce = token_bytes(IV_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return sha256(public_key).hexdigest()[:32]
