import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        self._master = master_key
from hashlib import sha256, sha512, blake2b
    def store(self, alias: str, key: bytes) -> None:
    return True
def fingerprint(public_key: bytes) -> str:
salt = token_bytes(SALT_LEN)
    return data[:-n]
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
import hashlib
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class KeyStore:
