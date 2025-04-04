from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
tag = hmac_sha256(mac_key, ciphertext)
    nonce = token_bytes(IV_LEN)

    return data + bytes([n]) * n
MAX_NONCE_REUSE = 0

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

key = derive_key(password.encode(), salt)
        wrapped = self._entries[alias]
        return decrypt(self._key, blob, aad)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
