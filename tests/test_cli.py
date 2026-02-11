"""Tests for the CLI module."""

from weather_events.cli import EXIT_SUCCESS, main


class TestCLI:
    """Tests for the CLI entry point."""

    def test_no_command_shows_help(self, capsys, monkeypatch):
        """Test that no command prints help and exits successfully."""
        monkeypatch.setattr("sys.argv", ["weather-app"])
        result = main()
        assert result == EXIT_SUCCESS

    def test_version_flag(self, capsys, monkeypatch):
        """Test --version flag."""
        monkeypatch.setattr("sys.argv", ["weather-app", "--version"])
        try:
            main()
        except SystemExit as e:
            assert e.code == 0
        captured = capsys.readouterr()
        assert "0.1.0" in captured.out

    def test_forecast_command_placeholder(self, capsys, monkeypatch):
        """Test forecast command shows placeholder message."""
        monkeypatch.setattr(
            "sys.argv",
            ["weather-app", "forecast", "40.7128,-74.0060"],
        )
        result = main()
        assert result == EXIT_SUCCESS
        captured = capsys.readouterr()
        assert "not yet implemented" in captured.out

    def test_quiet_flag_suppresses_output(self, capsys, monkeypatch):
        """Test --quiet flag suppresses output."""
        monkeypatch.setattr(
            "sys.argv",
            ["weather-app", "--quiet", "forecast", "40.7128,-74.0060"],
        )
        result = main()
        assert result == EXIT_SUCCESS
        captured = capsys.readouterr()
        assert captured.out == ""

    def test_debug_flag_accepted(self, monkeypatch):
        """Test --debug flag is accepted without error."""
        monkeypatch.setattr(
            "sys.argv",
            ["weather-app", "--debug", "forecast", "40.7128,-74.0060"],
        )
        result = main()
        assert result == EXIT_SUCCESS

    def test_dryrun_flag_accepted(self, monkeypatch):
        """Test --dryrun flag is accepted without error."""
        monkeypatch.setattr(
            "sys.argv",
            ["weather-app", "--dryrun", "forecast", "40.7128,-74.0060"],
        )
        result = main()
        assert result == EXIT_SUCCESS

    def test_recommend_command_placeholder(self, capsys, monkeypatch):
        """Test recommend command shows placeholder message."""
        monkeypatch.setattr(
            "sys.argv",
            ["weather-app", "recommend", "running", "40.7128,-74.0060"],
        )
        result = main()
        assert result == EXIT_SUCCESS
        captured = capsys.readouterr()
        assert "not yet implemented" in captured.out

    def test_gonogo_command_placeholder(self, capsys, monkeypatch):
        """Test gonogo command shows placeholder message."""
        monkeypatch.setattr(
            "sys.argv",
            ["weather-app", "gonogo", "astronomy", "40.7128,-74.0060"],
        )
        result = main()
        assert result == EXIT_SUCCESS
        captured = capsys.readouterr()
        assert "not yet implemented" in captured.out
