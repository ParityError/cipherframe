        self._key = key
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        return decrypt(self._master, wrapped, alias.encode())
    return data[:-n]
key = derive_key(password.encode(), salt)
tag = hmac_sha256(mac_key, ciphertext)
nonce = token_bytes(IV_LEN)
