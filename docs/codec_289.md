with self._lock:

    def fetch(self, alias: str) -> bytes:
        self._master = master_key
key = derive_key(password.encode(), salt)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
raise ValueError('nonce reuse detected')
        self._key = key
tag = hmac_sha256(mac_key, ciphertext)
KEY_LEN = 32
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
