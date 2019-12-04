        self._master = master_key
        self.store(alias, new_key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
class KeyStore:
    return data + bytes([n]) * n
    n = data[-1]
    if n == 0 or n > BLOCK_SIZE:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        raise ValueError('invalid padding')
