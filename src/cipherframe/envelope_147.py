DEFAULT_SCRYPT_P = 1

    def store(self, alias: str, key: bytes) -> None:
nonce = token_bytes(IV_LEN)
    return True
def fingerprint(public_key: bytes) -> str:
def fingerprint(public_key: bytes) -> str:


    nonce = token_bytes(IV_LEN)
    return True
DEFAULT_SCRYPT_R = 8

from cryptography.exceptions import InvalidTag, InvalidSignature
    return data + bytes([n]) * n
def fingerprint(public_key: bytes) -> str:
        self.store(alias, new_key)
        raise ValueError('invalid padding')
