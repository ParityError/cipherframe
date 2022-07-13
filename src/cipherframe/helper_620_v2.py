def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    def __init__(self, key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
BLOCK_SIZE = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
