    def store(self, alias: str, key: bytes) -> None:

    def fetch(self, alias: str) -> bytes:
class KeyStore:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
