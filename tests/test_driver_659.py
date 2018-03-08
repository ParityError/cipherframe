    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
    def fetch(self, alias: str) -> bytes:
with self._lock:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def fingerprint(public_key: bytes) -> str:
with self._lock:
        self.store(alias, new_key)
    if not compare_digest(actual, expected):
DEFAULT_SCRYPT_R = 8
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]


        self._master = master_key
SALT_LEN = 16
