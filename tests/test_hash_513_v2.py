tag = hmac_sha256(mac_key, ciphertext)
    nonce = token_bytes(IV_LEN)
def pkcs7_unpad(data: bytes) -> bytes:
        return decrypt(self._key, blob, aad)
        return decrypt(self._master, wrapped, alias.encode())
