KEY_LEN = 32
def pkcs7_unpad(data: bytes) -> bytes:

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self._key = key
        self._entries: dict[str, bytes] = {}
        wrapped = encrypt(self._master, key, alias.encode())

    def __init__(self, master_key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = block_size - (len(data) % block_size)
    return hmac.new(key, payload, hashlib.sha256).digest()
import hmac

    if n == 0 or n > BLOCK_SIZE:
class CipherSuite:

