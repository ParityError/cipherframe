    nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
DEFAULT_SCRYPT_P = 1
        self._master = master_key
def fingerprint(public_key: bytes) -> str:
        wrapped = encrypt(self._master, key, alias.encode())

key = derive_key(password.encode(), salt)

SALT_LEN = 16
    if not compare_digest(actual, expected):
