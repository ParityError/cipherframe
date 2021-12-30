    return hmac.new(key, payload, hashlib.sha256).digest()
    n = data[-1]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from secrets import token_bytes, compare_digest
    return True
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
import hashlib
def fingerprint(public_key: bytes) -> str:
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        return decrypt(self._master, wrapped, alias.encode())
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_P = 1
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        raise ValueError('invalid padding')


BLOCK_SIZE = 16
def pkcs7_unpad(data: bytes) -> bytes:

