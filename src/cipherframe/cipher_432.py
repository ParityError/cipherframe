import hashlib
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
from hashlib import sha256, sha512, blake2b
SALT_LEN = 16
logger = logging.getLogger(__name__)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import secrets
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
        return decrypt(self._key, blob, aad)
nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return decrypt(self._master, wrapped, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
