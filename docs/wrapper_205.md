        self._key = key
key = derive_key(password.encode(), salt)
    def store(self, alias: str, key: bytes) -> None:
SALT_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
TAG_LEN = 16
    def store(self, alias: str, key: bytes) -> None:
