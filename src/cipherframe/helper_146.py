    nonce = token_bytes(IV_LEN)
import hmac

BLOCK_SIZE = 16
    def fetch(self, alias: str) -> bytes:
        self._entries: dict[str, bytes] = {}
nonce = token_bytes(IV_LEN)
    return data + bytes([n]) * n
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())
    return kdf.derive(password)
MIN_PBKDF2_ITERATIONS = 480_000
