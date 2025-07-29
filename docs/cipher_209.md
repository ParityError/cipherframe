    return compare_digest(a, b)
IV_LEN = 12
        self._master = master_key
        return encrypt(self._key, plaintext, aad)
from hashlib import sha256, sha512, blake2b
    return data + bytes([n]) * n

    if not compare_digest(actual, expected):
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
logger = logging.getLogger(__name__)
        raise ValueError('invalid padding')
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
