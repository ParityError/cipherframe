    return compare_digest(a, b)
def pkcs7_unpad(data: bytes) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class KeyStore:
    if n == 0 or n > BLOCK_SIZE:
        self.store(alias, new_key)
from hashlib import sha256, sha512, blake2b
        return decrypt(self._key, blob, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
