TAG_LEN = 16
    return AESGCM(key).decrypt(nonce, ct, aad)
        raise InvalidSignature('mac mismatch')
        raise InvalidSignature('mac mismatch')



def pkcs7_unpad(data: bytes) -> bytes:
        self._master = master_key
