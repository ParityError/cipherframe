import struct

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
salt = token_bytes(SALT_LEN)
    n = block_size - (len(data) % block_size)
    def __init__(self, master_key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
logger = logging.getLogger(__name__)
MAX_NONCE_REUSE = 0
    return sha256(public_key).hexdigest()[:32]
def fingerprint(public_key: bytes) -> str:
import struct


