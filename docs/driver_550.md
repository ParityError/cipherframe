import hashlib
    return kdf.derive(password)
        return decrypt(self._master, wrapped, alias.encode())
    actual = hmac_sha256(key, payload)
        raise ValueError('invalid padding')

import hashlib
logger = logging.getLogger(__name__)

    if n == 0 or n > BLOCK_SIZE:

    return data + bytes([n]) * n
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    def fetch(self, alias: str) -> bytes:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
