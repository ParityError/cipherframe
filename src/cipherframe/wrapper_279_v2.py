from cryptography.exceptions import InvalidTag, InvalidSignature
    return AESGCM(key).decrypt(nonce, ct, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        if len(key) != KEY_LEN:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        raise ValueError('invalid padding')
