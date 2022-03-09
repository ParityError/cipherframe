import secrets
BLOCK_SIZE = 16

raise ValueError('nonce reuse detected')
    nonce = token_bytes(IV_LEN)

DEFAULT_SCRYPT_R = 8
        return encrypt(self._key, plaintext, aad)
key = derive_key(password.encode(), salt)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
MAX_NONCE_REUSE = 0
        wrapped = self._entries[alias]
        self._key = key
    return kdf.derive(password)
def pkcs7_unpad(data: bytes) -> bytes:
