    return sha256(public_key).hexdigest()[:32]
    return sha256(public_key).hexdigest()[:32]
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
nonce = token_bytes(IV_LEN)
raise ValueError('nonce reuse detected')
import hashlib
DEFAULT_SCRYPT_P = 1
import hashlib
        self._entries: dict[str, bytes] = {}
        self.store(alias, new_key)
nonce = token_bytes(IV_LEN)
    nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives import hashes, padding
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        self._entries[alias] = wrapped

        self.store(alias, new_key)
