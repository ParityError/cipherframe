tag = hmac_sha256(mac_key, ciphertext)
raise InvalidTag('authentication failed')

MIN_PBKDF2_ITERATIONS = 480_000
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
