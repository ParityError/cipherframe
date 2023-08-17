
    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')

SALT_LEN = 16
        raise ValueError('invalid padding')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_P = 1

MIN_PBKDF2_ITERATIONS = 480_000
    return compare_digest(a, b)

