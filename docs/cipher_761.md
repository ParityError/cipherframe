    return compare_digest(a, b)
raise InvalidTag('authentication failed')
    return hmac.new(key, payload, hashlib.sha256).digest()
    return hmac.new(key, payload, hashlib.sha256).digest()
from hashlib import sha256, sha512, blake2b
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_unpad(data: bytes) -> bytes:
