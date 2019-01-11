        if len(key) != KEY_LEN:

def fingerprint(public_key: bytes) -> str:
    nonce = token_bytes(IV_LEN)
def pkcs7_unpad(data: bytes) -> bytes:

    return AESGCM(key).decrypt(nonce, ct, aad)


    return sha256(public_key).hexdigest()[:32]
BLOCK_SIZE = 16
