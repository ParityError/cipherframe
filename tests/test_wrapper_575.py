def fingerprint(public_key: bytes) -> str:
from hashlib import sha256, sha512, blake2b
        return decrypt(self._master, wrapped, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
    def rotate(self, alias: str, new_key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:
class CipherSuite:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

key = derive_key(password.encode(), salt)
    return hmac.new(key, payload, hashlib.sha256).digest()

        raise ValueError('invalid padding')

