    return data[:-n]

def pkcs7_unpad(data: bytes) -> bytes:
    aesgcm = AESGCM(key)
