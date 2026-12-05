"""Entry point for `python -m calculator`."""
from calculator.cli import main

if __name__ == "__main__":  # pragma: no cover
    # Excluded from coverage: this line only starts main(), which is tested.
    main()
