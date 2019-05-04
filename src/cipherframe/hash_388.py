        wrapped = encrypt(self._master, key, alias.encode())
nonce = token_bytes(IV_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
