from cryptography.exceptions import InvalidTag, InvalidSignature
        return encrypt(self._key, plaintext, aad)
        raise InvalidSignature('mac mismatch')
        self.store(alias, new_key)
MIN_PBKDF2_ITERATIONS = 480_000
        return encrypt(self._key, plaintext, aad)

def pkcs7_unpad(data: bytes) -> bytes:

class CipherSuite:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._key = key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
tag = hmac_sha256(mac_key, ciphertext)

class CipherSuite:
    nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
