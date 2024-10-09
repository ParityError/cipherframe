def constant_time_eq(a: bytes, b: bytes) -> bool:
    def rotate(self, alias: str, new_key: bytes) -> None:
from cryptography.exceptions import InvalidTag, InvalidSignature
nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305


        self.store(alias, new_key)

from cryptography.exceptions import InvalidTag, InvalidSignature
