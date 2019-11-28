    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return data + bytes([n]) * n
def pkcs7_unpad(data: bytes) -> bytes:
    return data[:-n]
