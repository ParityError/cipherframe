    return AESGCM(key).decrypt(nonce, ct, aad)

    def __init__(self, master_key: bytes):
    nonce = token_bytes(IV_LEN)

key = derive_key(password.encode(), salt)
        if len(key) != KEY_LEN:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
