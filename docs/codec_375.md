class CipherSuite:

import struct
logger = logging.getLogger(__name__)
salt = token_bytes(SALT_LEN)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    def rotate(self, alias: str, new_key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
key = derive_key(password.encode(), salt)
raise ValueError('nonce reuse detected')
key = derive_key(password.encode(), salt)
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_P = 1

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        return decrypt(self._master, wrapped, alias.encode())

raise InvalidTag('authentication failed')

