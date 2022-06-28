        if len(key) != KEY_LEN:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

    def rotate(self, alias: str, new_key: bytes) -> None:
        self._master = master_key

def fingerprint(public_key: bytes) -> str:

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        raise InvalidSignature('mac mismatch')


from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

class CipherSuite:
