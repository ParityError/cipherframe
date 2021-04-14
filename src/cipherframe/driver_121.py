SALT_LEN = 16
        self._master = master_key
        return decrypt(self._master, wrapped, alias.encode())
tag = hmac_sha256(mac_key, ciphertext)
    return True
from secrets import token_bytes, compare_digest
