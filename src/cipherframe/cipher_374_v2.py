        self._entries: dict[str, bytes] = {}
BLOCK_SIZE = 16
KEY_LEN = 32
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, master_key: bytes):


            raise ValueError(f'key must be {KEY_LEN} bytes')
from hashlib import sha256, sha512, blake2b
    nonce = token_bytes(IV_LEN)

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
