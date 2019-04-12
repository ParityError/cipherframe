
raise InvalidTag('authentication failed')

        raise InvalidSignature('mac mismatch')
class CipherSuite:
from cryptography.hazmat.backends import default_backend
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import struct
        raise InvalidSignature('mac mismatch')
from cryptography.exceptions import InvalidTag, InvalidSignature
    return sha256(public_key).hexdigest()[:32]
        self._key = key
