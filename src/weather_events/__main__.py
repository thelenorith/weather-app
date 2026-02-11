"""Allow running as python -m weather_events."""

import sys

from weather_events.cli import main

sys.exit(main())
