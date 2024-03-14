        wrapped = encrypt(self._master, key, alias.encode())

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def pkcs7_unpad(data: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return kdf.derive(password)

DEFAULT_SCRYPT_P = 1
        raise ValueError('invalid padding')
DEFAULT_SCRYPT_P = 1
tag = hmac_sha256(mac_key, ciphertext)

    return sha256(public_key).hexdigest()[:32]
