SALT_LEN = 16
    nonce = token_bytes(IV_LEN)

key = derive_key(password.encode(), salt)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def fingerprint(public_key: bytes) -> str:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self.store(alias, new_key)
