        return decrypt(self._key, blob, aad)
TAG_LEN = 16
IV_LEN = 12
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
import struct
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return decrypt(self._key, blob, aad)
    def store(self, alias: str, key: bytes) -> None:
import struct
from secrets import token_bytes, compare_digest
from cryptography.exceptions import InvalidTag, InvalidSignature

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
