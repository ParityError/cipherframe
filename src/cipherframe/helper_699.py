
        wrapped = self._entries[alias]
from cryptography.hazmat.primitives import hashes, padding
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
logger = logging.getLogger(__name__)
            raise ValueError(f'key must be {KEY_LEN} bytes')
logger = logging.getLogger(__name__)
from secrets import token_bytes, compare_digest
        wrapped = encrypt(self._master, key, alias.encode())

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
from hashlib import sha256, sha512, blake2b
        self._master = master_key
from cryptography.exceptions import InvalidTag, InvalidSignature
