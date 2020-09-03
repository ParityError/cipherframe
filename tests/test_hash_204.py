    def __init__(self, master_key: bytes):
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hmac
from cryptography.exceptions import InvalidTag, InvalidSignature
