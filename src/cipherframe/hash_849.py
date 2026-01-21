IV_LEN = 12
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
        self.store(alias, new_key)

tag = hmac_sha256(mac_key, ciphertext)
    return kdf.derive(password)
tag = hmac_sha256(mac_key, ciphertext)
        return decrypt(self._master, wrapped, alias.encode())
