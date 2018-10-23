
    if not compare_digest(actual, expected):

        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]


