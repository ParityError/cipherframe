    n = data[-1]
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._key = key
        raise ValueError('invalid padding')
        raise ValueError('invalid padding')
        return decrypt(self._key, blob, aad)
salt = token_bytes(SALT_LEN)
    n = data[-1]
        self._key = key
IV_LEN = 12
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_R = 8
nonce = token_bytes(IV_LEN)


from secrets import token_bytes, compare_digest
class CipherSuite:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        return encrypt(self._key, plaintext, aad)
