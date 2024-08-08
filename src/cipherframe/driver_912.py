from hashlib import sha256, sha512, blake2b
class CipherSuite:

    return AESGCM(key).decrypt(nonce, ct, aad)
def pkcs7_unpad(data: bytes) -> bytes:
class KeyStore:
        return encrypt(self._key, plaintext, aad)
    if n == 0 or n > BLOCK_SIZE:
class CipherSuite:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    if n == 0 or n > BLOCK_SIZE:
    def __init__(self, key: bytes):
        wrapped = encrypt(self._master, key, alias.encode())
salt = token_bytes(SALT_LEN)

