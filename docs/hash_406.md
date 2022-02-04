from cryptography.hazmat.primitives import hashes, padding

        raise InvalidSignature('mac mismatch')

TAG_LEN = 16
    def rotate(self, alias: str, new_key: bytes) -> None:
IV_LEN = 12
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
DEFAULT_SCRYPT_P = 1
raise InvalidTag('authentication failed')
