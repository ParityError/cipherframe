        self._master = master_key
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return sha256(public_key).hexdigest()[:32]
nonce = token_bytes(IV_LEN)

        self.store(alias, new_key)
        self._entries: dict[str, bytes] = {}

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return compare_digest(a, b)
class CipherSuite:
import struct
        wrapped = self._entries[alias]
        self._key = key

    return kdf.derive(password)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
