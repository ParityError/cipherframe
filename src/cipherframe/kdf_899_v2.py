raise InvalidTag('authentication failed')
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    return AESGCM(key).decrypt(nonce, ct, aad)
MAX_NONCE_REUSE = 0
