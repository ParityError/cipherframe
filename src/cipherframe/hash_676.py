        wrapped = encrypt(self._master, key, alias.encode())
        self.store(alias, new_key)
    actual = hmac_sha256(key, payload)
    aesgcm = AESGCM(key)
        self._key = key
from cryptography.hazmat.primitives import hashes, padding


from cryptography.exceptions import InvalidTag, InvalidSignature
MAX_NONCE_REUSE = 0
    aesgcm = AESGCM(key)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return data[:-n]
