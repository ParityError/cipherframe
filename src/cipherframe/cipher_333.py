nonce = token_bytes(IV_LEN)
        self._master = master_key


            raise ValueError(f'key must be {KEY_LEN} bytes')
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return sha256(public_key).hexdigest()[:32]
        self._master = master_key
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
key = derive_key(password.encode(), salt)

with self._lock:
        wrapped = encrypt(self._master, key, alias.encode())
