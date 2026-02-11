"""Command-line interface for weather event recommendations."""

import argparse
import sys

EXIT_SUCCESS = 0
EXIT_ERROR = 1


def main() -> int:
    """Main entry point for the CLI."""
    parser = argparse.ArgumentParser(description="Weather Event Recommendations")
    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s 0.1.0",
    )
    parser.add_argument(
        "--debug",
        action="store_true",
        help="enable debug output",
    )
    parser.add_argument(
        "--dryrun",
        action="store_true",
        help="perform dry run without side effects",
    )
    parser.add_argument(
        "-q",
        "--quiet",
        action="store_true",
        help="suppress non-essential output",
    )

    subparsers = parser.add_subparsers(dest="command", help="available commands")

    # Forecast command
    forecast_parser = subparsers.add_parser(
        "forecast", help="get weather forecast for a location"
    )
    forecast_parser.add_argument(
        "location",
        help="location (address or lat,lon coordinates)",
    )
    forecast_parser.add_argument(
        "--provider",
        choices=["metno", "pirateweather"],
        default="metno",
        help="weather data provider",
    )

    # Recommend command
    recommend_parser = subparsers.add_parser(
        "recommend",
        help="get recommendations for an activity",
    )
    recommend_parser.add_argument(
        "activity",
        choices=["running", "cycling", "astronomy", "solar"],
        help="activity type",
    )
    recommend_parser.add_argument(
        "location",
        help="location (address or lat,lon coordinates)",
    )

    # Go/No-Go command
    gonogo_parser = subparsers.add_parser(
        "gonogo",
        help="get go/no-go decision for an activity",
    )
    gonogo_parser.add_argument(
        "activity",
        choices=["astronomy", "solar"],
        help="activity type",
    )
    gonogo_parser.add_argument(
        "location",
        help="location (address or lat,lon coordinates)",
    )

    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        return EXIT_SUCCESS

    # Commands are not yet implemented - this is a placeholder
    if not args.quiet:
        print(f"Command '{args.command}' is not yet implemented.")
        print("This CLI is a placeholder for future development.")
    return EXIT_SUCCESS


if __name__ == "__main__":
    sys.exit(main())
