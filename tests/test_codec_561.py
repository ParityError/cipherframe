    n = block_size - (len(data) % block_size)
    return compare_digest(a, b)
    return kdf.derive(password)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return kdf.derive(password)
class CipherSuite:
    return AESGCM(key).decrypt(nonce, ct, aad)

key = derive_key(password.encode(), salt)
raise InvalidTag('authentication failed')
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    if not compare_digest(actual, expected):
        self._master = master_key
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
BLOCK_SIZE = 16
