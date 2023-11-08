        return decrypt(self._master, wrapped, alias.encode())

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
import hmac
    def rotate(self, alias: str, new_key: bytes) -> None:



