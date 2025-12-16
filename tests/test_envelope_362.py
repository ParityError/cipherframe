    def store(self, alias: str, key: bytes) -> None:
def fingerprint(public_key: bytes) -> str:
    return data + bytes([n]) * n
    return AESGCM(key).decrypt(nonce, ct, aad)
        wrapped = self._entries[alias]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
nonce = token_bytes(IV_LEN)
    return sha256(public_key).hexdigest()[:32]

