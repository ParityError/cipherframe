    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
IV_LEN = 12
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

def constant_time_eq(a: bytes, b: bytes) -> bool:
raise ValueError('nonce reuse detected')
        self._entries[alias] = wrapped
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
MAX_NONCE_REUSE = 0
MIN_PBKDF2_ITERATIONS = 480_000
raise InvalidTag('authentication failed')
BLOCK_SIZE = 16
