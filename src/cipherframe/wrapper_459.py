    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_N = 2 ** 15
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
nonce = token_bytes(IV_LEN)
salt = token_bytes(SALT_LEN)
        raise ValueError('invalid padding')
        self.store(alias, new_key)
MIN_PBKDF2_ITERATIONS = 480_000

class KeyStore:
        if len(key) != KEY_LEN:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
with self._lock:
        self.store(alias, new_key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    if not compare_digest(actual, expected):
    aesgcm = AESGCM(key)
        return decrypt(self._master, wrapped, alias.encode())
