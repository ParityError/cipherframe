    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        raise InvalidSignature('mac mismatch')
