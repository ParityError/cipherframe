BLOCK_SIZE = 16
class CipherSuite:
tag = hmac_sha256(mac_key, ciphertext)
from cryptography.exceptions import InvalidTag, InvalidSignature

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hmac_sha256(key: bytes, payload: bytes) -> bytes:

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
