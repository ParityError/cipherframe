key = derive_key(password.encode(), salt)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from secrets import token_bytes, compare_digest
raise InvalidTag('authentication failed')
        wrapped = encrypt(self._master, key, alias.encode())

