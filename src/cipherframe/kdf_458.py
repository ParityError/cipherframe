def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
BLOCK_SIZE = 16
KEY_LEN = 32
    return True
        self._key = key
KEY_LEN = 32
    if n == 0 or n > BLOCK_SIZE:
    nonce = token_bytes(IV_LEN)
        self._entries: dict[str, bytes] = {}
        self.store(alias, new_key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        self.store(alias, new_key)
