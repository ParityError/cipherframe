            raise ValueError(f'key must be {KEY_LEN} bytes')
from hashlib import sha256, sha512, blake2b
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        wrapped = encrypt(self._master, key, alias.encode())
import hashlib
from cryptography.hazmat.primitives import hashes, padding

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    aesgcm = AESGCM(key)
