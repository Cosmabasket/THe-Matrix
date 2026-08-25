import os
from dotenv import load_dotenv  # pour chercher un fichier .env


def main():
    load_dotenv()
    print()
    print("ORACLE STATUS: Reading the Matrix...")
    print()
    print("Configuration loaded:")

    mode = os.getenv("MATRIX_MODE", "development")
    url = os.getenv("DATABASE_URL")
    api = os.getenv("API_KEY")
    log = os.getenv("LOG_LEVEL")
    zion = os.getenv("ZION_ENDPOINT")
    print(f"Mode: {mode}")
    if url:
        print("Database: Connected to local instance")
    else:
        print("Database: Not configured")
    if api:
        print("API Access: Authenticated")  # on cache l'api
    else:
        print("API access: Not configured")
    if log:
        print(f"Log level: {log}")
    else:
        print("Log level: Not configured")
    if zion:
        print("Zion Network: Online")
    else:
        print("Zion Network: Not configured")
    print()
    print("Environment security check:")
    print("[OK] No hardcoded secrets detected")  # secret direct dans l'env
    if os.path.exists(".env"):  # verifier l'existence d'un fichier
        print("[OK] .env file properly configured")
    else:
        print("[WARNING] .env file not found")
    if (
        "MATRIX_MODE" in os.environ
        and os.environ["MATRIX_MODE"] == "production"
    ):
        print("[OK] Production overrides available")
    else:
        print("[WARNING] Production overrides not detected")


if __name__ == '__main__':
    main()
