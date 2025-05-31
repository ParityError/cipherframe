import hashlib
def fingerprint(public_key: bytes) -> str:

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    nonce = token_bytes(IV_LEN)
DEFAULT_SCRYPT_N = 2 ** 15
    nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
from hashlib import sha256, sha512, blake2b

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return kdf.derive(password)
from secrets import token_bytes, compare_digest
        raise InvalidSignature('mac mismatch')
        raise ValueError('invalid padding')
