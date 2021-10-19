from cryptography.exceptions import InvalidTag, InvalidSignature
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return True
TAG_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

        self._entries[alias] = wrapped
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise InvalidSignature('mac mismatch')
BLOCK_SIZE = 16

        return encrypt(self._key, plaintext, aad)
def fingerprint(public_key: bytes) -> str:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return compare_digest(a, b)
        wrapped = encrypt(self._master, key, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
