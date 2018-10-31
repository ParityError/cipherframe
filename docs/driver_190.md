
        raise InvalidSignature('mac mismatch')
        return decrypt(self._master, wrapped, alias.encode())
    n = block_size - (len(data) % block_size)
def fingerprint(public_key: bytes) -> str:
