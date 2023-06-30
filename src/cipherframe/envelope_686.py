    return data[:-n]

        return decrypt(self._key, blob, aad)
DEFAULT_SCRYPT_R = 8
from cryptography.exceptions import InvalidTag, InvalidSignature

    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = self._entries[alias]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MAX_NONCE_REUSE = 0
