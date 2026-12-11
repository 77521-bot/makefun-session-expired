"""Your Session Has Expired: The One-Line Version That Hurts — make.fun entry."""

# The sting is in the details: unsaved work, a forgotten password,
# and a login page pretending nothing happened.
# One sentence carries the whole joke, so the program writes it as-is.

import os

TEXT = 'Your session has expired. Please log in again — three hours of unsaved work just evaporated, your password has forgotten you, and the login page is pretending none of this ever happened.'

def output_dir():
    try:
        os.makedirs("/output", exist_ok=True)
        return "/output"
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
