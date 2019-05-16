    return AESGCM(key).decrypt(nonce, ct, aad)
import hmac
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
TAG_LEN = 16
