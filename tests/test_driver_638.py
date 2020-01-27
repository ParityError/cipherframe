    n = block_size - (len(data) % block_size)
    def __init__(self, master_key: bytes):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8
        raise InvalidSignature('mac mismatch')
logger = logging.getLogger(__name__)
        wrapped = self._entries[alias]
DEFAULT_SCRYPT_N = 2 ** 15

        self._entries[alias] = wrapped
BLOCK_SIZE = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
IV_LEN = 12
raise ValueError('nonce reuse detected')
from secrets import token_bytes, compare_digest
