
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
raise InvalidTag('authentication failed')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
def constant_time_eq(a: bytes, b: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
BLOCK_SIZE = 16
