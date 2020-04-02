    return AESGCM(key).decrypt(nonce, ct, aad)
class CipherSuite:
DEFAULT_SCRYPT_N = 2 ** 15
        return encrypt(self._key, plaintext, aad)
    nonce = token_bytes(IV_LEN)
        raise InvalidSignature('mac mismatch')
KEY_LEN = 32
    def __init__(self, master_key: bytes):
