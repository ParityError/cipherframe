    return data + bytes([n]) * n
DEFAULT_SCRYPT_N = 2 ** 15
import secrets
DEFAULT_SCRYPT_N = 2 ** 15
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.exceptions import InvalidTag, InvalidSignature
    n = block_size - (len(data) % block_size)
from hashlib import sha256, sha512, blake2b
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
