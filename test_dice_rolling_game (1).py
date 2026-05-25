"""
Unit tests for dice_rolling_game.py
Run with: pytest test_dice_rolling_game.py -v
"""

import pytest
from unittest.mock import patch
from dice_rolling_game import roll_dice, display_results, get_num_dice, ask_play_again


class TestRollDice:
    def test_returns_correct_number_of_results(self):
        assert len(roll_dice(3)) == 3

    def test_single_dice(self):
        assert len(roll_dice(1)) == 1

    def test_all_values_in_valid_range(self):
        results = roll_dice(100)
        assert all(1 <= v <= 6 for v in results)

    def test_returns_list(self):
        assert isinstance(roll_dice(2), list)


class TestDisplayResults:
    def test_prints_correct_number_of_lines(self, capsys):
        display_results([3, 5, 1])
        captured = capsys.readouterr()
        assert captured.out.count("Dice") == 3

    def test_prints_values(self, capsys):
        display_results([4, 2])
        captured = capsys.readouterr()
        assert "4" in captured.out
        assert "2" in captured.out


class TestGetNumDice:
    @patch("builtins.input", return_value="3")
    def test_valid_input(self, mock_input):
        assert get_num_dice() == 3

    @patch("builtins.input", side_effect=["abc", "2"])
    def test_invalid_then_valid(self, mock_input):
        assert get_num_dice() == 2

    @patch("builtins.input", side_effect=["0", "1"])
    def test_zero_then_valid(self, mock_input):
        assert get_num_dice() == 1

    @patch("builtins.input", side_effect=["-5", "1"])
    def test_negative_then_valid(self, mock_input):
        assert get_num_dice() == 1


class TestAskPlayAgain:
    @patch("builtins.input", return_value="y")
    def test_yes(self, mock_input):
        assert ask_play_again() is True

    @patch("builtins.input", return_value="n")
    def test_no(self, mock_input):
        assert ask_play_again() is False

    @patch("builtins.input", side_effect=["maybe", "n"])
    def test_invalid_then_no(self, mock_input):
        assert ask_play_again() is False
