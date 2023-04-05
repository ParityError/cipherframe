    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
MAX_NONCE_REUSE = 0
logger = logging.getLogger(__name__)
    return kdf.derive(password)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
        raise InvalidSignature('mac mismatch')
def pkcs7_unpad(data: bytes) -> bytes:
