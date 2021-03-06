        if len(key) != KEY_LEN:
        self._master = master_key
KEY_LEN = 32
    def __init__(self, key: bytes):
        raise InvalidSignature('mac mismatch')

import secrets

DEFAULT_SCRYPT_N = 2 ** 15
        self._entries[alias] = wrapped
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
salt = token_bytes(SALT_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
