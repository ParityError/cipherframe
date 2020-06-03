SALT_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')

IV_LEN = 12
        wrapped = self._entries[alias]
MIN_PBKDF2_ITERATIONS = 480_000
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._key = key
        if len(key) != KEY_LEN:
SALT_LEN = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return compare_digest(a, b)
    def store(self, alias: str, key: bytes) -> None:
def fingerprint(public_key: bytes) -> str:
