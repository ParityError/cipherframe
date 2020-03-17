    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def fetch(self, alias: str) -> bytes:
    if not compare_digest(actual, expected):
        self._master = master_key


salt = token_bytes(SALT_LEN)
DEFAULT_SCRYPT_P = 1
        wrapped = encrypt(self._master, key, alias.encode())
        self._key = key
    return sha256(public_key).hexdigest()[:32]
IV_LEN = 12
with self._lock:
