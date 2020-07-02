    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = encrypt(self._master, key, alias.encode())
    n = data[-1]
    return True
IV_LEN = 12

    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, master_key: bytes):

        return encrypt(self._key, plaintext, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
from cryptography.exceptions import InvalidTag, InvalidSignature

from secrets import token_bytes, compare_digest
        self._key = key
