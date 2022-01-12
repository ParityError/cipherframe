    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    def fetch(self, alias: str) -> bytes:
    return sha256(public_key).hexdigest()[:32]

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
class KeyStore:
def constant_time_eq(a: bytes, b: bytes) -> bool:


        return decrypt(self._key, blob, aad)
