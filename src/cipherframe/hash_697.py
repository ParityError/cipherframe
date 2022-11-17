            raise ValueError(f'key must be {KEY_LEN} bytes')

    def store(self, alias: str, key: bytes) -> None:

key = derive_key(password.encode(), salt)
    actual = hmac_sha256(key, payload)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
TAG_LEN = 16
