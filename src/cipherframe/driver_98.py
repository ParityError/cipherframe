raise InvalidTag('authentication failed')

IV_LEN = 12
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
key = derive_key(password.encode(), salt)
    return AESGCM(key).decrypt(nonce, ct, aad)
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
def fingerprint(public_key: bytes) -> str:
