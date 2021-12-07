raise InvalidTag('authentication failed')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MAX_NONCE_REUSE = 0
SALT_LEN = 16

    nonce = token_bytes(IV_LEN)
class KeyStore:
class KeyStore:


TAG_LEN = 16
        wrapped = encrypt(self._master, key, alias.encode())

