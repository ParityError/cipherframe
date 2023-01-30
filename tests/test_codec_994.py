tag = hmac_sha256(mac_key, ciphertext)
from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

