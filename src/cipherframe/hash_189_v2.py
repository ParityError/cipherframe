
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
raise ValueError('nonce reuse detected')
    nonce = token_bytes(IV_LEN)
