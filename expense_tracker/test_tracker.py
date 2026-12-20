import argparse
import datetime

import main
import models
import pytest
import tracker


@pytest.fixture
def my_expense_tracker():
    return tracker.ExpenseTracker()


@pytest.fixture
def filled_tracker(my_expense_tracker):
    my_expense_tracker.add("Coffee", 900, "food", datetime.date(2026, 12, 19))
    my_expense_tracker.add("Bacon Sub", 1000, "food", datetime.date(2026, 12, 20))
    my_expense_tracker.add(
        "Gym membership", 100000, "health", datetime.date(2026, 6, 29)
    )
    return my_expense_tracker


def test_add(my_expense_tracker):
    my_expense_tracker.add("Coffee", 900, "food", datetime.date(2026, 12, 19))
    assert my_expense_tracker.all_expenses[0].id == 1


def test_add_2(my_expense_tracker):
    my_expense_tracker.add("Coffee", 900, "food", datetime.date(2026, 12, 19))
    my_expense_tracker.add("Bacon Sub", 1000, "food", datetime.date(2026, 12, 20))
    assert my_expense_tracker.all_expenses[1].id == 2


def test_delete_removes_only_that_expense(filled_tracker):
    filled_tracker.delete(1)
    remaining_ids = [e.id for e in filled_tracker.all_expenses]
    assert remaining_ids == [2, 3]


def test_delete_last_remaining_leaves_empty_list():
    expense_tracker = tracker.ExpenseTracker()
    expense_tracker.add("Coffee", 900, "food", datetime.date(2026, 12, 19))
    expense_tracker.delete(1)
    assert expense_tracker.all_expenses == []


def test_delete_same_id_twice_raises(filled_tracker):
    filled_tracker.delete(1)
    with pytest.raises(models.IdNotFoundError):
        filled_tracker.delete(1)


def test_delete_missing_id_raises(filled_tracker):
    with pytest.raises(models.IdNotFoundError):
        filled_tracker.delete(99)


def test_delete_highest_then_add_does_not_reuse_id(filled_tracker):
    filled_tracker.delete(3)
    filled_tracker.add("Pizza", 580, "food", datetime.date(2026, 12, 15))
    assert filled_tracker.all_expenses[-1].id not in [1, 2, 3]


def test_delete_highest_save_load_shouldnt_reuse_id(tmp_path, filled_tracker):
    file = tmp_path / "expense_1.json"
    filled_tracker.delete(3)
    filled_tracker.save(file)
    new_tracker = tracker.ExpenseTracker()
    new_tracker.load(file)
    new_tracker.add("Pizza", 580, "food", datetime.date(2026, 12, 15))
    assert new_tracker.all_expenses[-1].id not in [1, 2, 3]


@pytest.mark.parametrize(
    "target_category, target_month, expected_ids",
    [
        (None, None, [1, 2, 3]),
        ("health", None, [3]),
        (None, "2026-12", [1, 2]),
        ("food", "2026-06", []),
        (None, "2026-01", []),
    ],
)
def test_multiple_conditions_for_filter(
    filled_tracker, target_category, target_month, expected_ids
):
    assert [
        e.id for e in filled_tracker.filter(target_category, target_month)
    ] == expected_ids


def test_filter_doesnt_change_all_expenses(filled_tracker):
    expected_ids = [1, 2, 3]
    filled_tracker.filter("food", "2026-12")
    current_ids = [e.id for e in filled_tracker.all_expenses]
    assert current_ids == expected_ids


def test_december_total(filled_tracker):
    assert filled_tracker.total("2026-12") == 1900


def test_total_empty_month(filled_tracker):
    assert filled_tracker.total("2026-07") == 0


def test_save_then_load_returns_same_expenses(tmp_path, filled_tracker):
    # Arrange
    file = tmp_path / "test_expenses_1.json"
    filled_tracker.save(file)
    expense_tracker_2 = tracker.ExpenseTracker()
    # Act
    expense_tracker_2.load(file)
    # Assert
    assert expense_tracker_2.all_expenses == filled_tracker.all_expenses


def test_save_empty_tracker_then_load_empty_tracker_returns_empty(tmp_path):
    # Arrange
    file = tmp_path / "test_empty.json"
    empty_tracker = tracker.ExpenseTracker()
    empty_tracker.save(file)
    tracker_2 = tracker.ExpenseTracker()
    # Act
    tracker_2.load(file)
    # Assert
    assert tracker_2.all_expenses == []


def test_loading_a_missing_file_returns_empty(tmp_path):
    file = tmp_path / "non_existent_file.json"
    # tmp_path / "non_existent_file.json" only builds the address
    # only once something is written on it does the file exist
    assert not file.exists()
    empty_tracker = tracker.ExpenseTracker()
    empty_tracker.load(file)
    assert empty_tracker.all_expenses == []


def test_loading_corrupt_file_raises_error(tmp_path):
    file = tmp_path / "Corrupt_file.json"
    file.write_text('[{"Title": "Coffee"}')
    tracker_1 = tracker.ExpenseTracker()
    with pytest.raises(models.CorruptFileError):
        tracker_1.load(file)


@pytest.mark.parametrize(
    "month, expected_month",
    [("2026-12", "2026-12"), ("2026-7", "2026-07"), ("2026-07", "2026-07")],
)
def test_parse_month_with_valid_inputs(month, expected_month):
    assert main.parse_month(month) == expected_month


@pytest.mark.parametrize("month", ["2026-12-20", "banana", "2026-13", "", "2026-0"])
def test_parse_month_with_invalid_inputs(month):
    with pytest.raises(ValueError):
        main.parse_month(month)


def test_positive_cents():
    assert main.positive_cents("500") == 500
    assert main.positive_cents("1") == 1


@pytest.mark.parametrize("invalid_costs_ints", ["0", "-5"])
def test_negative_and_zero_inputs(invalid_costs_ints):
    with pytest.raises(argparse.ArgumentTypeError):
        main.positive_cents(invalid_costs_ints)


@pytest.mark.parametrize("invalid_costs_non_ints", ["banana", "3.50"])
def test_with_non_int_strings(invalid_costs_non_ints):
    with pytest.raises(ValueError):
        main.positive_cents(invalid_costs_non_ints)


def test_migration_of_old_list_works_and_max_id_is_correct(tmp_path):
    file = tmp_path / "Old_format.json"
    file.write_text("""[
  {
    "title": "Coffee",
    "cost_cents": 450,
    "category": "food",
    "date": "2026-07-19",
    "id": 1
  },
  {
    "title": "Coffee",
    "cost_cents": 450,
    "category": "food",
    "date": "2026-07-19",
    "id": 2
  }]""")
    new_tracker = tracker.ExpenseTracker()
    new_tracker.load(file)
    assert new_tracker.last_id == 2
    new_tracker.add("Coffee", 900, "food", datetime.date(2026, 12, 15))
    assert new_tracker.all_expenses[-1].id == 3
