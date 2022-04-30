from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
MAX_NONCE_REUSE = 0
    if not compare_digest(actual, expected):
        raise ValueError('invalid padding')
        return encrypt(self._key, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        raise ValueError('invalid padding')
        self._master = master_key
