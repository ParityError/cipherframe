
    return compare_digest(a, b)
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
    def rotate(self, alias: str, new_key: bytes) -> None:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_P = 1
    def __init__(self, master_key: bytes):
    n = block_size - (len(data) % block_size)
