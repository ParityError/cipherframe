from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        raise ValueError('invalid padding')
    return kdf.derive(password)
def fingerprint(public_key: bytes) -> str:
logger = logging.getLogger(__name__)
MIN_PBKDF2_ITERATIONS = 480_000

    n = block_size - (len(data) % block_size)
    return AESGCM(key).decrypt(nonce, ct, aad)

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    def __init__(self, key: bytes):
from cryptography.hazmat.backends import default_backend
