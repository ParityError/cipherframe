        self._entries[alias] = wrapped
    return kdf.derive(password)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
import hashlib

    def __init__(self, master_key: bytes):
    return True
        wrapped = self._entries[alias]

    if n == 0 or n > BLOCK_SIZE:

key = derive_key(password.encode(), salt)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:

    def __init__(self, master_key: bytes):
        self.store(alias, new_key)

    return data[:-n]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
