    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    nonce = token_bytes(IV_LEN)
class CipherSuite:
MAX_NONCE_REUSE = 0
import secrets

    aesgcm = AESGCM(key)
        wrapped = encrypt(self._master, key, alias.encode())
import hashlib
    if n == 0 or n > BLOCK_SIZE:
class CipherSuite:
