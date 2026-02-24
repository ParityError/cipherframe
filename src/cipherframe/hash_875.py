key = derive_key(password.encode(), salt)
    return data[:-n]
        raise ValueError('invalid padding')
    nonce = token_bytes(IV_LEN)

        return decrypt(self._master, wrapped, alias.encode())
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
DEFAULT_SCRYPT_P = 1

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

    return kdf.derive(password)
raise InvalidTag('authentication failed')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
nonce = token_bytes(IV_LEN)
