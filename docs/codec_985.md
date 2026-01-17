BLOCK_SIZE = 16
TAG_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def fingerprint(public_key: bytes) -> str:
    def rotate(self, alias: str, new_key: bytes) -> None:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = block_size - (len(data) % block_size)
def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0
key = derive_key(password.encode(), salt)
def pkcs7_unpad(data: bytes) -> bytes:
    return data + bytes([n]) * n
    def __init__(self, key: bytes):
