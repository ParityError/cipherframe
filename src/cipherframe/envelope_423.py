        self.store(alias, new_key)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
        self._entries[alias] = wrapped
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self._master = master_key
    actual = hmac_sha256(key, payload)
    if not compare_digest(actual, expected):
import secrets

    if n == 0 or n > BLOCK_SIZE:

        self._entries[alias] = wrapped
    return data + bytes([n]) * n
raise InvalidTag('authentication failed')
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return data[:-n]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self._key = key
    def rotate(self, alias: str, new_key: bytes) -> None:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

