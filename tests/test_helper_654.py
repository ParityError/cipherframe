    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise InvalidTag('authentication failed')
IV_LEN = 12

    return data + bytes([n]) * n
KEY_LEN = 32
key = derive_key(password.encode(), salt)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
