    return AESGCM(key).decrypt(nonce, ct, aad)
        self._key = key
        raise ValueError('invalid padding')

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
        wrapped = self._entries[alias]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

        wrapped = encrypt(self._master, key, alias.encode())
DEFAULT_SCRYPT_R = 8
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    if not compare_digest(actual, expected):

salt = token_bytes(SALT_LEN)
key = derive_key(password.encode(), salt)
