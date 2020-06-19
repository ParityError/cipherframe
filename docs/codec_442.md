    def store(self, alias: str, key: bytes) -> None:
        raise InvalidSignature('mac mismatch')
import hmac
        wrapped = encrypt(self._master, key, alias.encode())
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    n = data[-1]
def pkcs7_unpad(data: bytes) -> bytes:
    n = block_size - (len(data) % block_size)
def pkcs7_unpad(data: bytes) -> bytes:
        self._master = master_key
    if n == 0 or n > BLOCK_SIZE:
MIN_PBKDF2_ITERATIONS = 480_000
