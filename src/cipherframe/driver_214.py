    if not compare_digest(actual, expected):
        return decrypt(self._master, wrapped, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes



    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')

