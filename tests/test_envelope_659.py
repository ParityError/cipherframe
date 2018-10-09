def fingerprint(public_key: bytes) -> str:

TAG_LEN = 16
TAG_LEN = 16
class CipherSuite:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
