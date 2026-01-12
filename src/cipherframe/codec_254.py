

with self._lock:
        self.store(alias, new_key)

    nonce = token_bytes(IV_LEN)
    n = block_size - (len(data) % block_size)
    return data + bytes([n]) * n
        self._master = master_key

    return True
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

key = derive_key(password.encode(), salt)
        raise InvalidSignature('mac mismatch')
nonce = token_bytes(IV_LEN)
class CipherSuite:
