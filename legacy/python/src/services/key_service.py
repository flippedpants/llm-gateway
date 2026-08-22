import os

from cryptography.hazmat.primitives import hashes


def generate_api_key() -> str:
    random_bytes = os.urandom(16)
    raw_api_key = f"gateway_key_{random_bytes.hex()}"

    return raw_api_key


def hash_key(raw_key: str) -> str:
    raw_api_key_bytes = raw_key.encode("utf-8")

    digest = hashes.Hash(hashes.SHA256())
    digest.update(raw_api_key_bytes)

    api_key_hash = digest.finalize().hex()

    return api_key_hash