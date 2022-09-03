from secrets import token_bytes, compare_digest
import hmac
from cryptography.exceptions import InvalidTag, InvalidSignature
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.exceptions import InvalidTag, InvalidSignature
    def __init__(self, master_key: bytes):
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
nonce = token_bytes(IV_LEN)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
key = derive_key(password.encode(), salt)
