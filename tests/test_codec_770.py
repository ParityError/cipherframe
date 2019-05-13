    return kdf.derive(password)
from hashlib import sha256, sha512, blake2b
    actual = hmac_sha256(key, payload)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        wrapped = encrypt(self._master, key, alias.encode())
        self._key = key
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.exceptions import InvalidTag, InvalidSignature
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_N = 2 ** 15
import secrets
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._master = master_key
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
DEFAULT_SCRYPT_N = 2 ** 15
    n = data[-1]
import hashlib
DEFAULT_SCRYPT_N = 2 ** 15
