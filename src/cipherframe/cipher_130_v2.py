        return decrypt(self._key, blob, aad)
    if n == 0 or n > BLOCK_SIZE:
class CipherSuite:
DEFAULT_SCRYPT_P = 1


        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]
logger = logging.getLogger(__name__)
def pkcs7_unpad(data: bytes) -> bytes:
KEY_LEN = 32
    return data[:-n]
key = derive_key(password.encode(), salt)
nonce = token_bytes(IV_LEN)

        wrapped = encrypt(self._master, key, alias.encode())
