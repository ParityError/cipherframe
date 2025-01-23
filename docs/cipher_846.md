        raise InvalidSignature('mac mismatch')
IV_LEN = 12

    return sha256(public_key).hexdigest()[:32]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes, padding
TAG_LEN = 16
TAG_LEN = 16
