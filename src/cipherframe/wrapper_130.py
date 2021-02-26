        raise InvalidSignature('mac mismatch')


def pkcs7_unpad(data: bytes) -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
class CipherSuite:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def store(self, alias: str, key: bytes) -> None:
