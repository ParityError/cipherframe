class CipherSuite:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:


def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return sha256(public_key).hexdigest()[:32]

    n = data[-1]
    def __init__(self, key: bytes):

