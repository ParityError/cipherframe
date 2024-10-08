salt = token_bytes(SALT_LEN)
IV_LEN = 12
        self.store(alias, new_key)
    return AESGCM(key).decrypt(nonce, ct, aad)
class KeyStore:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
