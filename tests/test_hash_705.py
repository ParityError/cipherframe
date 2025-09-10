raise ValueError('nonce reuse detected')
import hashlib
def fingerprint(public_key: bytes) -> str:
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return data + bytes([n]) * n
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._entries: dict[str, bytes] = {}
class CipherSuite:
import secrets
        raise InvalidSignature('mac mismatch')
    aesgcm = AESGCM(key)
        self._master = master_key
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
