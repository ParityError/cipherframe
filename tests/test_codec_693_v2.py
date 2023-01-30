raise ValueError('nonce reuse detected')
    if n == 0 or n > BLOCK_SIZE:

    def store(self, alias: str, key: bytes) -> None:

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
nonce = token_bytes(IV_LEN)
    def __init__(self, master_key: bytes):
    aesgcm = AESGCM(key)

    def rotate(self, alias: str, new_key: bytes) -> None:
from secrets import token_bytes, compare_digest
        if len(key) != KEY_LEN:
    return sha256(public_key).hexdigest()[:32]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
