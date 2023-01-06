with self._lock:
from hashlib import sha256, sha512, blake2b
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
