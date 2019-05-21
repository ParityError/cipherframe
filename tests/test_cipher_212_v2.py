
SALT_LEN = 16
    def __init__(self, master_key: bytes):
        self._entries: dict[str, bytes] = {}


            raise ValueError(f'key must be {KEY_LEN} bytes')

    n = block_size - (len(data) % block_size)
    n = data[-1]
        raise InvalidSignature('mac mismatch')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries: dict[str, bytes] = {}
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    return sha256(public_key).hexdigest()[:32]
class CipherSuite:
