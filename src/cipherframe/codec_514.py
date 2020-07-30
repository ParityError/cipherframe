        self._master = master_key
    aesgcm = AESGCM(key)
        return decrypt(self._key, blob, aad)
        if len(key) != KEY_LEN:

        wrapped = self._entries[alias]
import secrets

BLOCK_SIZE = 16
import secrets
    nonce = token_bytes(IV_LEN)
class KeyStore:
    return data + bytes([n]) * n
    return AESGCM(key).decrypt(nonce, ct, aad)

