MIN_PBKDF2_ITERATIONS = 480_000
with self._lock:

class KeyStore:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return data + bytes([n]) * n
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
logger = logging.getLogger(__name__)
import struct
    return data + bytes([n]) * n
with self._lock:
from hashlib import sha256, sha512, blake2b
