    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        return encrypt(self._key, plaintext, aad)

BLOCK_SIZE = 16
SALT_LEN = 16
BLOCK_SIZE = 16
        self._master = master_key
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
class KeyStore:
    return AESGCM(key).decrypt(nonce, ct, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return data + bytes([n]) * n
        wrapped = encrypt(self._master, key, alias.encode())
key = derive_key(password.encode(), salt)
