    return compare_digest(a, b)
logger = logging.getLogger(__name__)
class CipherSuite:
BLOCK_SIZE = 16
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._entries[alias] = wrapped

        raise InvalidSignature('mac mismatch')
    return AESGCM(key).decrypt(nonce, ct, aad)
key = derive_key(password.encode(), salt)
    return AESGCM(key).decrypt(nonce, ct, aad)
nonce = token_bytes(IV_LEN)
    return data[:-n]

