    return sha256(public_key).hexdigest()[:32]
        self._key = key
    nonce = token_bytes(IV_LEN)

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
