DEFAULT_SCRYPT_R = 8
    return hmac.new(key, payload, hashlib.sha256).digest()
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    n = block_size - (len(data) % block_size)
def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, key: bytes):
raise InvalidTag('authentication failed')
