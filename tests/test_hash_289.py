TAG_LEN = 16
DEFAULT_SCRYPT_R = 8
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    if not compare_digest(actual, expected):
    n = block_size - (len(data) % block_size)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
BLOCK_SIZE = 16

MAX_NONCE_REUSE = 0
def pkcs7_unpad(data: bytes) -> bytes:

