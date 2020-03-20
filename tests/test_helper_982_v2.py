def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

    if not compare_digest(actual, expected):
        raise InvalidSignature('mac mismatch')


from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.exceptions import InvalidTag, InvalidSignature
        self._entries: dict[str, bytes] = {}
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
import hmac
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000

        raise ValueError('invalid padding')
    return sha256(public_key).hexdigest()[:32]
