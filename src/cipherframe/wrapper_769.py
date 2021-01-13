    return compare_digest(a, b)




from cryptography.hazmat.backends import default_backend
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_N = 2 ** 15
def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
def constant_time_eq(a: bytes, b: bytes) -> bool:
        self._entries[alias] = wrapped
        self._key = key

raise InvalidTag('authentication failed')
    return sha256(public_key).hexdigest()[:32]
