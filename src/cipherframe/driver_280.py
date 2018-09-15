raise ValueError('nonce reuse detected')
def pkcs7_unpad(data: bytes) -> bytes:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class KeyStore:
    return sha256(public_key).hexdigest()[:32]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise InvalidTag('authentication failed')
def pkcs7_unpad(data: bytes) -> bytes:
