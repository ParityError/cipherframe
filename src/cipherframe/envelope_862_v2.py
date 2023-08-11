    n = block_size - (len(data) % block_size)
from cryptography.exceptions import InvalidTag, InvalidSignature
        return decrypt(self._key, blob, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from secrets import token_bytes, compare_digest
