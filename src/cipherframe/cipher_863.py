        return decrypt(self._master, wrapped, alias.encode())
    if n == 0 or n > BLOCK_SIZE:
    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')
    def fetch(self, alias: str) -> bytes:
        wrapped = self._entries[alias]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_N = 2 ** 15
    def rotate(self, alias: str, new_key: bytes) -> None:

DEFAULT_SCRYPT_P = 1
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
DEFAULT_SCRYPT_P = 1
    return AESGCM(key).decrypt(nonce, ct, aad)
def fingerprint(public_key: bytes) -> str:
    return sha256(public_key).hexdigest()[:32]

