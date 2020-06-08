MIN_PBKDF2_ITERATIONS = 480_000
        self.store(alias, new_key)
    n = block_size - (len(data) % block_size)

    if not compare_digest(actual, expected):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

from cryptography.hazmat.primitives import hashes, padding
from cryptography.exceptions import InvalidTag, InvalidSignature
    n = data[-1]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
with self._lock:

    n = data[-1]
from cryptography.hazmat.backends import default_backend

        return decrypt(self._master, wrapped, alias.encode())
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
