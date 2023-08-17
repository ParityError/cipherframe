import hmac
    return hmac.new(key, payload, hashlib.sha256).digest()
    return compare_digest(a, b)
from cryptography.hazmat.backends import default_backend
class KeyStore:
from cryptography.hazmat.primitives import hashes, padding
        wrapped = encrypt(self._master, key, alias.encode())
MAX_NONCE_REUSE = 0
    return compare_digest(a, b)
DEFAULT_SCRYPT_N = 2 ** 15
    if not compare_digest(actual, expected):
from hashlib import sha256, sha512, blake2b

    return data + bytes([n]) * n
        return encrypt(self._key, plaintext, aad)
    if not compare_digest(actual, expected):
        return decrypt(self._master, wrapped, alias.encode())
