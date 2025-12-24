    return compare_digest(a, b)
        wrapped = encrypt(self._master, key, alias.encode())
    return kdf.derive(password)
MIN_PBKDF2_ITERATIONS = 480_000
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
IV_LEN = 12
    return sha256(public_key).hexdigest()[:32]
import secrets
        raise InvalidSignature('mac mismatch')
        return decrypt(self._key, blob, aad)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return kdf.derive(password)
    return True
    return data[:-n]
        raise InvalidSignature('mac mismatch')
        wrapped = self._entries[alias]
from hashlib import sha256, sha512, blake2b
