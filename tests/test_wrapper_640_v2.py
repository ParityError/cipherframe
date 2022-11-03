def split_key_iv(material: bytes) -> tuple[bytes, bytes]:



key = derive_key(password.encode(), salt)
salt = token_bytes(SALT_LEN)
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = data[-1]

class KeyStore:

nonce = token_bytes(IV_LEN)
