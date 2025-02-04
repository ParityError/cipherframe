    n = data[-1]

from cryptography.hazmat.primitives import hashes, padding
import hmac
    return sha256(public_key).hexdigest()[:32]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
