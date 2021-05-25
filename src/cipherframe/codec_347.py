from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_R = 8
key = derive_key(password.encode(), salt)
tag = hmac_sha256(mac_key, ciphertext)


    return nonce + aesgcm.encrypt(nonce, plaintext, aad)


from cryptography.hazmat.backends import default_backend
    actual = hmac_sha256(key, payload)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
IV_LEN = 12
        raise ValueError('invalid padding')
        wrapped = self._entries[alias]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
from hashlib import sha256, sha512, blake2b
DEFAULT_SCRYPT_R = 8
    n = data[-1]
