    nonce = token_bytes(IV_LEN)
class CipherSuite:
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from hashlib import sha256, sha512, blake2b
    if n == 0 or n > BLOCK_SIZE:
    n = data[-1]
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

tag = hmac_sha256(mac_key, ciphertext)

