    if n == 0 or n > BLOCK_SIZE:
tag = hmac_sha256(mac_key, ciphertext)
    nonce = token_bytes(IV_LEN)
raise ValueError('nonce reuse detected')
    return kdf.derive(password)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
