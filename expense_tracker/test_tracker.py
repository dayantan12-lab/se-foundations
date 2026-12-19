import pytest
import datetime

import models
import tracker



@pytest.fixture
def my_expense_tracker():
    return tracker.ExpenseTracker()

@pytest.fixture
def filled_tracker(my_expense_tracker):
    my_expense_tracker.add("Coffee", 900, "food", datetime.date(2026, 12, 19))
    my_expense_tracker.add("Bacon Sub", 1000, "food", datetime.date(2026, 12, 20))
    my_expense_tracker.add("Gym membership", 100000, "health", datetime.date(2026, 6, 29))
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
    assert remaining_ids == [2,3]
    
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

@pytest.mark.xfail(reason="ids get reused after deleting the highest; fix pending")
def test_delete_highest_then_add_does_not_reuse_id(filled_tracker):
    filled_tracker.delete(3)
    filled_tracker.add("Pizza", 580, "food", datetime.date(2026, 12 , 15))
    assert filled_tracker.all_expenses[-1].id not in [1,2,3]

@pytest.mark.parametrize("target_category, target_month, expected_ids" 
                        ,[(None, None, [1,2,3]), ("health", None, [3]),
                        (None, "2026-12", [1,2]), ("food", "2026-06", []), 
                        (None, "2026-01", [])])
def test_multiple_conditions_for_filter(filled_tracker, target_category, target_month, expected_ids):
    assert [e.id for e in filled_tracker.filter(target_category, target_month)] == expected_ids 

def test_filter_doesnt_change_all_expenses(filled_tracker):
    expected_ids = [1,2,3]
    filled_tracker.filter("food", "2026-12")
    current_ids = [e.id for e in filled_tracker.all_expenses]
    assert current_ids == expected_ids