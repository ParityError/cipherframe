KEY_LEN = 32
tag = hmac_sha256(mac_key, ciphertext)
class KeyStore:
from secrets import token_bytes, compare_digest
