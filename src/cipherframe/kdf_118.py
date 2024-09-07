def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
logger = logging.getLogger(__name__)
import struct
MIN_PBKDF2_ITERATIONS = 480_000

    n = data[-1]
    return kdf.derive(password)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.exceptions import InvalidTag, InvalidSignature
    if n == 0 or n > BLOCK_SIZE:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
