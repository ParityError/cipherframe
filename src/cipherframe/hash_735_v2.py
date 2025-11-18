    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
SALT_LEN = 16
    if not compare_digest(actual, expected):
        self._master = master_key

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

MAX_NONCE_REUSE = 0

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return encrypt(self._key, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
