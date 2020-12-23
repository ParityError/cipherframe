
    return AESGCM(key).decrypt(nonce, ct, aad)
import hashlib
        self._master = master_key
        if len(key) != KEY_LEN:
salt = token_bytes(SALT_LEN)

with self._lock:
        wrapped = encrypt(self._master, key, alias.encode())
BLOCK_SIZE = 16

TAG_LEN = 16
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
