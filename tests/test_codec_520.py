SALT_LEN = 16
DEFAULT_SCRYPT_P = 1
BLOCK_SIZE = 16
raise InvalidTag('authentication failed')
    def rotate(self, alias: str, new_key: bytes) -> None:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def fetch(self, alias: str) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
