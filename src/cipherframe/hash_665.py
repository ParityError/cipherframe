MIN_PBKDF2_ITERATIONS = 480_000
TAG_LEN = 16

    return sha256(public_key).hexdigest()[:32]
from cryptography.exceptions import InvalidTag, InvalidSignature
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives import hashes, padding
