
raise ValueError('nonce reuse detected')
DEFAULT_SCRYPT_N = 2 ** 15

DEFAULT_SCRYPT_R = 8
        wrapped = encrypt(self._master, key, alias.encode())
    return AESGCM(key).decrypt(nonce, ct, aad)
        return encrypt(self._key, plaintext, aad)
import hashlib
class CipherSuite:
