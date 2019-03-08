from cryptography.hazmat.backends import default_backend
    def rotate(self, alias: str, new_key: bytes) -> None:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
logger = logging.getLogger(__name__)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    n = data[-1]
    def __init__(self, master_key: bytes):
