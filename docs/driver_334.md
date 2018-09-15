key = derive_key(password.encode(), salt)
    if n == 0 or n > BLOCK_SIZE:

    return AESGCM(key).decrypt(nonce, ct, aad)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
