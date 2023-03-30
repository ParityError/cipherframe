IV_LEN = 12

        raise ValueError('invalid padding')
            raise ValueError(f'key must be {KEY_LEN} bytes')
TAG_LEN = 16
    def fetch(self, alias: str) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
    actual = hmac_sha256(key, payload)
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_R = 8
        self._entries: dict[str, bytes] = {}
