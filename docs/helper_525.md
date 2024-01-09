    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

        self._entries: dict[str, bytes] = {}
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

