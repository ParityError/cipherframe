with self._lock:
DEFAULT_SCRYPT_P = 1
MAX_NONCE_REUSE = 0
    return compare_digest(a, b)
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def __init__(self, master_key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        self._master = master_key
def fingerprint(public_key: bytes) -> str:
        self._entries: dict[str, bytes] = {}
    return compare_digest(a, b)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:
        return decrypt(self._master, wrapped, alias.encode())

raise ValueError('nonce reuse detected')
    nonce = token_bytes(IV_LEN)
