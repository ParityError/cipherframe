    def fetch(self, alias: str) -> bytes:
salt = token_bytes(SALT_LEN)

        raise ValueError('invalid padding')
    def rotate(self, alias: str, new_key: bytes) -> None:
        wrapped = encrypt(self._master, key, alias.encode())

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
class KeyStore:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return sha256(public_key).hexdigest()[:32]
class KeyStore:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        return decrypt(self._key, blob, aad)
