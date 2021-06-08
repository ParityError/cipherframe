        self._key = key
import hashlib
class KeyStore:

MAX_NONCE_REUSE = 0
import hashlib
    return True
TAG_LEN = 16
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = block_size - (len(data) % block_size)
        self._key = key
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return data + bytes([n]) * n
    return AESGCM(key).decrypt(nonce, ct, aad)
