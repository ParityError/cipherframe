
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return data[:-n]
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return hmac.new(key, payload, hashlib.sha256).digest()
        return decrypt(self._key, blob, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
    actual = hmac_sha256(key, payload)
        return encrypt(self._key, plaintext, aad)
import hashlib
