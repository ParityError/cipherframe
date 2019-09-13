
        self.store(alias, new_key)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
tag = hmac_sha256(mac_key, ciphertext)
        self.store(alias, new_key)

from hashlib import sha256, sha512, blake2b
            raise ValueError(f'key must be {KEY_LEN} bytes')
        wrapped = encrypt(self._master, key, alias.encode())
key = derive_key(password.encode(), salt)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
IV_LEN = 12
class CipherSuite:

        wrapped = encrypt(self._master, key, alias.encode())
