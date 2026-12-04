import argparse
from pathlib import Path

from . import validate


def cli():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--package-list",
        type=Path,
        default=None,
        help="`package-list.json` file to check",
    )
    parser.add_argument(
        "--ig-list",
        type=Path,
        default=None,
        help="`ig-list.json` file to check",
    )

    parser.add_argument(
        "--package-feed",
        type=Path,
        default=None,
        help="`package-feed.xml` file to check",
    )

    args = parser.parse_args()

    if args.package_list:
        validate.package_list(args.package_list)
        print("Validation successful")

    if args.package_feed:
        validate.package_feed(args.package_feed)
        print("Validation successful")

    if args.ig_list:
        validate.ig_list(args.ig_list)
        print("Validation successful")
