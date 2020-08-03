    n = data[-1]
raise InvalidTag('authentication failed')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
MIN_PBKDF2_ITERATIONS = 480_000

DEFAULT_SCRYPT_R = 8
    def __init__(self, master_key: bytes):

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_P = 1



DEFAULT_SCRYPT_P = 1
            raise ValueError(f'key must be {KEY_LEN} bytes')
DEFAULT_SCRYPT_R = 8
