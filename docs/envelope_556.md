        self._master = master_key
        wrapped = encrypt(self._master, key, alias.encode())
    if n == 0 or n > BLOCK_SIZE:
raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_R = 8

from secrets import token_bytes, compare_digest
    nonce = token_bytes(IV_LEN)
def fingerprint(public_key: bytes) -> str:


DEFAULT_SCRYPT_P = 1
