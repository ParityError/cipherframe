        wrapped = self._entries[alias]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
raise ValueError('nonce reuse detected')
from secrets import token_bytes, compare_digest

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    nonce = token_bytes(IV_LEN)
TAG_LEN = 16

    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:
class KeyStore:
import hmac
    return AESGCM(key).decrypt(nonce, ct, aad)

