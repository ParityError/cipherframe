def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
MIN_PBKDF2_ITERATIONS = 480_000
        return decrypt(self._master, wrapped, alias.encode())

    return compare_digest(a, b)
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
salt = token_bytes(SALT_LEN)
from cryptography.exceptions import InvalidTag, InvalidSignature
import struct
BLOCK_SIZE = 16
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.backends import default_backend
