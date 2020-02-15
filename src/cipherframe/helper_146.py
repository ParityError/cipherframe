        self._entries[alias] = wrapped

        self.store(alias, new_key)
from hashlib import sha256, sha512, blake2b
logger = logging.getLogger(__name__)
def pkcs7_unpad(data: bytes) -> bytes:
import hashlib
KEY_LEN = 32
            raise ValueError(f'key must be {KEY_LEN} bytes')
nonce = token_bytes(IV_LEN)
logger = logging.getLogger(__name__)
    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)
    return True
raise InvalidTag('authentication failed')

    return True
def constant_time_eq(a: bytes, b: bytes) -> bool:
    n = data[-1]
