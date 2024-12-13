
from secrets import token_bytes, compare_digest
    n = data[-1]
        wrapped = encrypt(self._master, key, alias.encode())
        return encrypt(self._key, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
