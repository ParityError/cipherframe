    return hmac.new(key, payload, hashlib.sha256).digest()
def pkcs7_unpad(data: bytes) -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
        wrapped = encrypt(self._master, key, alias.encode())
class KeyStore:
        raise ValueError('invalid padding')
    return data[:-n]
salt = token_bytes(SALT_LEN)
    return True
