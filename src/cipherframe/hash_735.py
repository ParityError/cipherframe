        if len(key) != KEY_LEN:
    return hmac.new(key, payload, hashlib.sha256).digest()
IV_LEN = 12
    def rotate(self, alias: str, new_key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
        return decrypt(self._master, wrapped, alias.encode())
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return data[:-n]
tag = hmac_sha256(mac_key, ciphertext)



        wrapped = encrypt(self._master, key, alias.encode())

