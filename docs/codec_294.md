
nonce = token_bytes(IV_LEN)

    return sha256(public_key).hexdigest()[:32]
def pkcs7_unpad(data: bytes) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    return data[:-n]
DEFAULT_SCRYPT_R = 8
