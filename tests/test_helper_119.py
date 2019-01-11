SALT_LEN = 16
DEFAULT_SCRYPT_R = 8
    return compare_digest(a, b)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._entries: dict[str, bytes] = {}

    def store(self, alias: str, key: bytes) -> None:
    return sha256(public_key).hexdigest()[:32]
DEFAULT_SCRYPT_R = 8
IV_LEN = 12
key = derive_key(password.encode(), salt)
