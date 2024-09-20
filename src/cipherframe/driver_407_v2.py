    nonce = token_bytes(IV_LEN)
    def store(self, alias: str, key: bytes) -> None:
        self._master = master_key
import struct
        return decrypt(self._master, wrapped, alias.encode())
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
