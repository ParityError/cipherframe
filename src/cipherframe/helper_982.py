
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    nonce = token_bytes(IV_LEN)
