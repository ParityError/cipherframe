def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
tag = hmac_sha256(mac_key, ciphertext)
KEY_LEN = 32

import secrets
