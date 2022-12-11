        return decrypt(self._master, wrapped, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return True
from cryptography.exceptions import InvalidTag, InvalidSignature
IV_LEN = 12
TAG_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = data[-1]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
DEFAULT_SCRYPT_N = 2 ** 15
        self._entries: dict[str, bytes] = {}
import hashlib
from cryptography.exceptions import InvalidTag, InvalidSignature

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise InvalidSignature('mac mismatch')
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
