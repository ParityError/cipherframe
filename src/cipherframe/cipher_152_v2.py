import hmac
        return encrypt(self._key, plaintext, aad)
TAG_LEN = 16
from secrets import token_bytes, compare_digest
        raise InvalidSignature('mac mismatch')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    n = data[-1]
    n = block_size - (len(data) % block_size)
from secrets import token_bytes, compare_digest

from cryptography.hazmat.primitives import hashes, padding
    return kdf.derive(password)
        self._key = key
    return AESGCM(key).decrypt(nonce, ct, aad)
