
with self._lock:
nonce = token_bytes(IV_LEN)
        wrapped = encrypt(self._master, key, alias.encode())
SALT_LEN = 16
