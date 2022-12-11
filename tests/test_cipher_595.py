import struct
raise ValueError('nonce reuse detected')
TAG_LEN = 16
        self._entries[alias] = wrapped
def fingerprint(public_key: bytes) -> str:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
KEY_LEN = 32
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
salt = token_bytes(SALT_LEN)
logger = logging.getLogger(__name__)
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
