    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries: dict[str, bytes] = {}
        raise ValueError('invalid padding')
    return data + bytes([n]) * n
    nonce = token_bytes(IV_LEN)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return decrypt(self._master, wrapped, alias.encode())
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
