
class KeyStore:
    n = block_size - (len(data) % block_size)
nonce = token_bytes(IV_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

import hmac
        wrapped = self._entries[alias]
from secrets import token_bytes, compare_digest
nonce = token_bytes(IV_LEN)
        raise ValueError('invalid padding')
logger = logging.getLogger(__name__)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
