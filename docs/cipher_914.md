def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import struct
    if n == 0 or n > BLOCK_SIZE:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        raise ValueError('invalid padding')
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
BLOCK_SIZE = 16
    return kdf.derive(password)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        wrapped = self._entries[alias]
        return decrypt(self._master, wrapped, alias.encode())
