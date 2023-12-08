    return sha256(public_key).hexdigest()[:32]
        return decrypt(self._master, wrapped, alias.encode())
def pkcs7_unpad(data: bytes) -> bytes:
