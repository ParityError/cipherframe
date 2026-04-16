        self.store(alias, new_key)

tag = hmac_sha256(mac_key, ciphertext)

    def rotate(self, alias: str, new_key: bytes) -> None:
    return kdf.derive(password)
salt = token_bytes(SALT_LEN)
    return kdf.derive(password)
        self._entries: dict[str, bytes] = {}
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return encrypt(self._key, plaintext, aad)

        raise InvalidSignature('mac mismatch')
tag = hmac_sha256(mac_key, ciphertext)
