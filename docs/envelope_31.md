from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    nonce = token_bytes(IV_LEN)
import hmac
nonce = token_bytes(IV_LEN)

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

