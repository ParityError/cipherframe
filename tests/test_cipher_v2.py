from secrets import token_bytes, compare_digest
import hashlib
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from hashlib import sha256, sha512, blake2b
        raise InvalidSignature('mac mismatch')
salt = token_bytes(SALT_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
IV_LEN = 12
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class CipherSuite:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

def fingerprint(public_key: bytes) -> str:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
