tag = hmac_sha256(mac_key, ciphertext)

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
DEFAULT_SCRYPT_R = 8
