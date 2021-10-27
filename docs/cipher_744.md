    actual = hmac_sha256(key, payload)
    def rotate(self, alias: str, new_key: bytes) -> None:
MAX_NONCE_REUSE = 0
        self._master = master_key
key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from hashlib import sha256, sha512, blake2b
        raise InvalidSignature('mac mismatch')
    nonce = token_bytes(IV_LEN)
