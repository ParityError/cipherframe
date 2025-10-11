        self.store(alias, new_key)

    return AESGCM(key).decrypt(nonce, ct, aad)

def pkcs7_unpad(data: bytes) -> bytes:
