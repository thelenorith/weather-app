# Test Plan

> This document describes the testing strategy for this project. It serves as
> the single source of truth for testing decisions and rationale.

## Overview

**Project:** weather-event-recommendations
**Primary functionality:** Rule-based weather event recommendation system for outdoor activities

## Testing Philosophy

This project follows the [ap-base Testing Standards](https://github.com/jewzaam/ap-base/tree/main/standards/testing.md).

Key testing principles for this project:
- Tests must have teeth -- every test should be capable of failing when the code it tests is broken
- Functionality over coverage -- 80% meaningful coverage beats 100% superficial coverage
- TDD for bug fixes -- write a failing test before fixing a bug

## Test Categories

### Unit Tests
Tests for isolated functions with mocked dependencies.

| Module | Function | Test Coverage | Notes |
|--------|----------|---------------|-------|
| `models/location.py` | `Coordinates`, `Location` | Core validation, parsing, boundary values | |
| `models/weather.py` | `CloudCover`, `Wind`, `Precipitation`, `HourlyForecast`, `Forecast` | Data models, unit conversions, condition flags | |
| `models/weather.py` | `get_relative_temperature_f()` | Wind, rain, sun altitude adjustments | |
| `models/weather.py` | `SunEffectConfig.calculate_sun_factor()` | Interpolation, boundary values | |
| `rules/conditions.py` | `Condition.evaluate()` | All operators and condition types | |
| `rules/engine.py` | `RuleEngine`, `evaluate_conditions()` | Condition evaluation, scoring, caching | |
| `recommendations/gear.py` | `GearRule`, `GearRecommender` | Rule matching, exclusive rules, recommendations | |
| `recommendations/go_no_go.py` | `GoNoGoEvaluator`, `AstronomyGoNoGoEvaluator`, `SolarObservingEvaluator` | Weighted factors, blocking factors, decisions | |
| `recommendations/time_slots.py` | `TimeSlotFinder` | Slot finding, scoring, duration requirements | |
| `astronomy/calculator.py` | `get_sun_position()`, `get_moon_position()`, `get_twilight_times()` | Position calculations, twilight ordering | |

### Integration Tests
Tests for multiple components working together.

| Workflow | Components | Test Coverage | Notes |
|----------|-----------|---------------|-------|
| Forecast evaluation | RuleEngine + Activity + HourlyForecast | End-to-end decision making | |
| Time slot finding | TimeSlotFinder + RuleEngine + Forecast | Finding optimal windows | |
| Gear recommendations | GearRecommender + HourlyForecast | Recommending gear for conditions | |

## Untested Areas

| Area | Reason Not Tested |
|------|-------------------|
| `providers/metno.py` | External API -- requires mocking HTTP layer, planned |
| `providers/pirateweather.py` | External API -- requires mocking HTTP layer, planned |
| `api/` routes | FastAPI stub -- not yet implemented |
| `auth/` | Authentication stub -- not yet implemented |
| `calendar/` | Calendar integration stub -- not yet implemented |
| `database/` | Database models stub -- not yet implemented |
| `cli.py` | Placeholder CLI -- not yet implemented |
| `config.py` | Pydantic settings -- validated by framework |

## Bug Fix Testing Protocol

All bug fixes to existing functionality must follow TDD:
1. Write a failing test that exposes the bug
2. Verify the test fails before implementing the fix
3. Implement the fix
4. Verify the test passes
5. Verify reverting the fix causes the test to fail again
6. Commit test and fix together with issue reference

### Regression Tests

| Issue | Test | Description |
|-------|------|-------------|
| | | |

## Coverage Goals

**Target:** 80%+ line coverage

**Philosophy:** Coverage measures completeness, not quality. Focus on testing behavior,
covering edge cases, and ensuring assertions verify expected outcomes.

## Running Tests

    make test           # Run all tests
    make coverage       # Run with coverage
    pytest tests/test_rules.py::TestCondition::test_temperature_greater_than  # Run specific test

## Test Data

Test data is:
- Generated programmatically in fixtures where possible (see `tests/conftest.py`)
- No static fixture files currently required
- All test forecasts, locations, and activities are created via pytest fixtures

**No Git LFS** -- all test data must be small (< 100KB) or generated.

## Maintenance

When modifying this project:
1. **Adding features**: Add tests for new functionality after implementation
2. **Fixing bugs**: Follow TDD protocol above (test first, then fix)
3. **Refactoring**: Existing tests should pass without modification
4. **Removing features**: Remove associated tests

## Changelog

| Date | Change | Rationale |
|------|--------|-----------|
| 2024-01-01 | Initial test plan | Project creation |
