tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
class KeyStore:
from secrets import token_bytes, compare_digest
import hmac
MIN_PBKDF2_ITERATIONS = 480_000

from cryptography.hazmat.primitives import hashes, padding
import hmac
