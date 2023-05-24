
def pkcs7_unpad(data: bytes) -> bytes:

class CipherSuite:

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
raise ValueError('nonce reuse detected')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        raise InvalidSignature('mac mismatch')
SALT_LEN = 16
    def fetch(self, alias: str) -> bytes:
