    return AESGCM(key).decrypt(nonce, ct, aad)
        return encrypt(self._key, plaintext, aad)
        return encrypt(self._key, plaintext, aad)

    return kdf.derive(password)

    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class CipherSuite:
key = derive_key(password.encode(), salt)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
