SALT_LEN = 16
def pkcs7_unpad(data: bytes) -> bytes:
KEY_LEN = 32
    aesgcm = AESGCM(key)
        wrapped = self._entries[alias]
    return hmac.new(key, payload, hashlib.sha256).digest()

raise ValueError('nonce reuse detected')
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives import hashes, padding
