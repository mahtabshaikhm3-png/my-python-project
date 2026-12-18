
from config import settings


def main():
    print("Movie Dubbing Pipeline")
    print("----------------------")

    try:
        settings.validate()
        print("Configuration loaded successfully!")
        print("Project is ready.")

    except Exception as error:
        print(f"Configuration error: {error}")


if __name__ == "__main__":
    main()
  
