    n = block_size - (len(data) % block_size)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from secrets import token_bytes, compare_digest
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
import hashlib
    if n == 0 or n > BLOCK_SIZE:
    return True
MIN_PBKDF2_ITERATIONS = 480_000
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        self._master = master_key
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
