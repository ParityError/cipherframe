def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

        self._master = master_key
