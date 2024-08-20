    if n == 0 or n > BLOCK_SIZE:
    n = data[-1]
        return decrypt(self._master, wrapped, alias.encode())
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    if not compare_digest(actual, expected):
class KeyStore:
    if n == 0 or n > BLOCK_SIZE:
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from hashlib import sha256, sha512, blake2b
        return encrypt(self._key, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

DEFAULT_SCRYPT_N = 2 ** 15
        raise InvalidSignature('mac mismatch')
