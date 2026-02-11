# weather-event-recommendations

[![Test](https://github.com/thelenorith/weather-app/workflows/Test/badge.svg)](https://github.com/thelenorith/weather-app/actions/workflows/test.yml)
[![Coverage](https://github.com/thelenorith/weather-app/workflows/Coverage%20Check/badge.svg)](https://github.com/thelenorith/weather-app/actions/workflows/coverage.yml)
[![Lint](https://github.com/thelenorith/weather-app/workflows/Lint/badge.svg)](https://github.com/thelenorith/weather-app/actions/workflows/lint.yml)
[![Format](https://github.com/thelenorith/weather-app/workflows/Format%20Check/badge.svg)](https://github.com/thelenorith/weather-app/actions/workflows/format.yml)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

A flexible, rule-based weather event recommendation system for outdoor activities. Evaluates weather conditions against customizable requirements to help plan activities.

## Documentation

This tool is part of the weather event recommendations system. For comprehensive documentation:

- **[Getting Started](docs/getting-started.md)** - Setup and first steps
- **[Calendar Integration](docs/calendar-integration.md)** - Calendar provider setup
- **[UX Comparison](docs/ux-comparison.md)** - Legacy vs new application
- **[Security](docs/security.md)** - Authentication and data protection

## Overview

This application helps plan outdoor activities by evaluating weather conditions against customizable requirements.

Key features:

- **Multi-source Weather Data**: Support for multiple weather providers (MET Norway, Pirate Weather) with a canonical data format
- **Activity-Based Rules**: Define requirements for different activities (running, cycling, astronomy, solar observation)
- **Gear Recommendations**: Personalized clothing/gear suggestions based on weather conditions
- **Go/No-Go Decisions**: Weighted scoring system for making activity decisions
- **Time Slot Optimization**: Find optimal weather windows within a forecast period
- **Astronomical Calculations**: Accurate sun/moon positions, twilight times using astropy

## Installation

```bash
# Development (editable with dev dependencies)
make install-dev

# From Git
pip install git+https://github.com/thelenorith/weather-app.git
```

## Usage

```bash
# Get a weather forecast
weather-app forecast "40.7128,-74.0060"

# Get gear recommendations for running
weather-app recommend running "40.7128,-74.0060"

# Get go/no-go decision for astronomy
weather-app gonogo astronomy "40.7128,-74.0060"

# Common flags
weather-app --debug forecast "40.7128,-74.0060"
weather-app --quiet recommend running "40.7128,-74.0060"
weather-app --dryrun gonogo astronomy "40.7128,-74.0060"
```

### Python API

```python
from datetime import datetime, timezone
from weather_events.models.location import Coordinates
from weather_events.models.activity import create_running_activity
from weather_events.providers import MetNoProvider
from weather_events.rules import RuleEngine

# Define location
coords = Coordinates(latitude=40.7128, longitude=-74.0060)

# Get forecast
async with MetNoProvider(user_agent="my-app/1.0 contact@example.com") as provider:
    forecast = await provider.get_forecast(coords)

# Evaluate conditions for running
activity = create_running_activity()
engine = RuleEngine()
decision = engine.make_decision(forecast.hourly[0], activity)

print(f"Decision: {decision.decision}")
print(f"Score: {decision.score:.1f}")
print(f"Summary: {decision.summary}")
```

## Development

```bash
# Run all checks (format, lint, typecheck, test, coverage)
make

# Individual targets
make format       # Format code with black and ruff
make lint         # Run linters (flake8, ruff, black --check)
make typecheck    # Run mypy type checker
make test         # Run tests
make coverage     # Run tests with coverage (requires 80%)
```
