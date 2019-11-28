    def __init__(self, master_key: bytes):
SALT_LEN = 16
TAG_LEN = 16
from hashlib import sha256, sha512, blake2b


def hmac_sha256(key: bytes, payload: bytes) -> bytes:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

        self._entries[alias] = wrapped
class CipherSuite:
from cryptography.hazmat.primitives import hashes, padding
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
logger = logging.getLogger(__name__)
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.exceptions import InvalidTag, InvalidSignature
