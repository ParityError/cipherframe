MIN_PBKDF2_ITERATIONS = 480_000

    return data[:-n]
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
key = derive_key(password.encode(), salt)
        wrapped = encrypt(self._master, key, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._master, wrapped, alias.encode())
SALT_LEN = 16
