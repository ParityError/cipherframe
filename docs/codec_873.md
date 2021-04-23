    n = data[-1]
    nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
    def store(self, alias: str, key: bytes) -> None:
    return data + bytes([n]) * n
raise ValueError('nonce reuse detected')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
class CipherSuite:

