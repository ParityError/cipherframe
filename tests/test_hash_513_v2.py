from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
class CipherSuite:
KEY_LEN = 32
    actual = hmac_sha256(key, payload)
    return compare_digest(a, b)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return decrypt(self._key, blob, aad)
    actual = hmac_sha256(key, payload)
from cryptography.exceptions import InvalidTag, InvalidSignature
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        return decrypt(self._key, blob, aad)
