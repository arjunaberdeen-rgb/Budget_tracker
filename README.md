# Personal Budget Tracker - README [cite.221] [cite.216]

## Overview[cite.218]

This is a console-based application for tracking personal income and expenses. The program stores transactions in memory and lets users add, view, delete, and summarize their financial data by category. It generate reports like overall summary of transactions and expenses summary.

**Key Features:**

- Add income and expense transactions with categories
- List all transactions with formatted display
- Delete transactions with validation
- View overall financial summary (income, expenses, net balance)
- View expense breakdown by category

## Code Structure [cite.219]

The codebase is organized into logical sections for maintainability:

```
budget_tracker.py
├── Constants & Configuration
│   ├── MENU_OPTIONS (menu text dictionary)
│   ├── TRANSACTION_TYPES (type mappings)
│   └── transactions (global data store)
│
├── Input Validation
│   ├── get_valid_amount() - validates positive numbers
│   └── get_valid_transaction_index() - validates user selection
│
├── Formatting & Display
│   ├── currency() - GBP formatting 
│   ├── display_menu() - shows main menu
│   ├── format_transaction() - single transaction formatting
│   ├── print_overall_summary() - financial summary display
│   └── print_category_summary() - category breakdown display
│
├── Transaction Operations
│   ├── add_transaction() - creates new transactions
│   ├── list_transactions() - displays all transactions
│   └── delete_transaction() - removes transactions
│
├── Summary & Reporting
│   ├── calculate_summary() - computes totals
│   ├── calculate_category_totals() - expense breakdown
│   └── print_summary_by_category() - category report
│
├── Menu Handlers (one per menu option)
│   ├── handle_add_income()
│   ├── handle_add_expense()
│   ├── handle_list_transactions()
│   ├── handle_delete_transaction()
│   ├── handle_overall_summary()
│   ├── handle_category_summary()
│   └── handle_exit()
│
└── Main Application
    └── application_loop() - main control flow using dispatch table
```

## How to Run the Programme  [cite.222] [cite.217]

**Requirements:**
- Python 3.6 or higher

**To execute the programme:**

```bash
python budget_tracker.py
```

Once running, the application will display a menu with options 1-7. Enter the number corresponding to your desired action and follow the on-screen prompts.

## Assumptions and Limitations

### Data Storage
- All data is stored in memory and lost when the program exits
- No file saving or export features
- Each run starts with an empty transaction list

### Input Rules
- Amounts displayed in GBP (£) with two decimal places
- Amounts must be between £0.01 and £1,000,000.00
- Categories and descriptions are free text (no validation)
- Categories are case-sensitive ("Food" and "food" are different)

### Features Not Included
- Cannot edit transactions (must delete and re-add)
- No income category printed in the summary 
- No search or filter functionality
- No timestamps or date tracking
- No budget limits or warnings
- No undo feature for deletions

## Error Handling [cite.216] [cite.218]

The program validates all user input to prevent crashes and data errors:

### Amount Validation
Checks that amounts are:
- Numeric (rejects text like "abc")
- Positive (rejects zero and negative numbers)
- Within limits (£0.01 to £1,000,000.00)

Examples:
- `"abc"` → "Invalid amount. Please enter a positive number."
- `"-50"` → "Invalid amount. Please enter a positive number."
- `"0.001"` → "Amount too small. Minimum amount is £0.01."
- `"1500000"` → "Amount too large. Maximum amount is £1,000,000.00."

### Deletion Validation
When deleting transactions:
- Shows list first so user can see available options
- Rejects non-numeric input
- Rejects out-of-range numbers
- Allows cancellation by entering 0
- Confirms deletion with transaction details

### Menu Validation
- Invalid menu choices show error and redisplay menu
- Program never crashes, always returns to menu

### Empty List Handling [cite.219]
All operations check for empty lists:
- List: "No transactions found."
- Delete: Returns to menu without prompting
- Summary: Shows £0.00 for all values
- Category: "No expenses found to summarise by category."

## Design Approach [cite.219]

The code uses a modular structure with separate functions for different tasks:
- **Validation functions** check user input and can be reused
- **Display functions** handle all output formatting
- **Operation functions** manage transactions (add, list, delete)
- **Menu handlers** connect menu choices to actions using a dispatch table (dictionary lookup instead of long if/elif chains)

## Test Plan [cite.216]

All features were tested manually with various inputs to verify correct behavior.

### Test Coverage 
- Input validation (invalid amounts, out-of-range values)
- Empty list operations (list, delete, summaries)
- Deletion (invalid input, cancellation, successful removal)
- Calculations (income, expenses, category totals)
- Menu navigation (invalid choices)

### Sample Test Results

| Test                  | Input                         | Result                                |Status|
|-----------------------|-------------------------------|---------------------------------------|------|
| Valid amount          | `2500.50`                     | Accepted and formatted as £2,500.50   | ✅   |
| Invalid amount        | `abc`, `-50`, `0`             | Error message, no transaction added   | ✅   |
| Below minimum         | `0.001`                       | "Amount too small..."                 | ✅   |
| Above maximum         | `1500000`                     | "Amount too large..."                 | ✅   |
| Empty list operations | List/Delete/Summary           | Appropriate messages, no crash        | ✅   |
| Delete validation     | `abc`, `99`, `0`              | Error/cancel/success as expected      | ✅   |
| Calculations          | Income £3500, Expenses £1100  | Net: £2,400.00 (correct)              | ✅   |
| Category totals       | Food: £150 + £100             | Total: £250.00 (correct)              | ✅   |

## Completion Report

### Task 1: Code Documentation Standard
✅ **Complete**
- All 19 functions have docstrings with purpose, parameters, and return values
- Top-level module docstring added with author, version, and requirements
- Comments explain complex logic and mark major code sections

### Task 2: Menu and Application Setup
✅ **Complete**
- `display_menu()` shows all 7 options clearly formatted as specified in requirements
- `application_loop()` implements main program loop that runs continuously until user chooses to exit
- Dispatch table pattern (dictionary mapping menu choices to handler functions) handles menu choices cleanly and eliminates long if/elif chains
- Invalid choices display helpful error messages and automatically redisplay the menu
- Program structure ensures robust error handling and smooth user experience

### Task 3: Adding a Categorised Transaction
✅ **Complete**
- `add_transaction()` is a flexible function that handles both Income and Expense transaction types
- `get_valid_amount()` performs comprehensive input validation: rejects non-numeric input, zero values, negative numbers, amounts below £0.01, and amounts exceeding £1,000,000
- Creates transaction dictionary with all required fields: type, amount, description, and category
- Displays clear confirmation message after successfully adding each transaction
- User-friendly prompts guide input for each field

### Task 4: Listing Transactions
✅ **Complete**
- `list_transactions()` displays all entries with clear 1-based numbering for easy reference
- Handles empty transaction list gracefully by showing "No transactions found" message
- Consistent format for each entry: `1. [Income] - £2,500.50 - Monthly Salary (Category: Salary)`
- `format_transaction()` helper function keeps formatting logic centralized and code maintainable
- Clear visual presentation makes it easy to review all financial activity

### Task 5: Deleting a Transaction
✅ **Complete**
- `delete_transaction()` first displays the full transaction list, then prompts user to select which transaction to delete
- `get_valid_transaction_index()` validates user selection with retry loop until valid input received
- Users can enter 0 at any time to cancel the deletion operation
- Confirmation message displays the details of the deleted transaction for verification
- Prevents accidental deletions and handles all edge cases safely

### Task 6: Financial Summaries
✅ **Complete**
- `calculate_summary()` uses explicit loops (not built-in sum() function) to compute total income, total expenses, and net balance as per requirements
- `print_overall_summary()` displays formatted financial totals with proper GBP currency formatting
- `calculate_category_totals()` groups all expenses by category using dictionary accumulation pattern
- `print_category_summary()` shows detailed expense breakdown by category with individual and total amounts
- Handles empty transaction lists safely, displaying £0.00 values and appropriate messages
- All calculations verified for accuracy with test data

# Acknowledgements

A special thanks to course coordinators Dewei Yei and Miles Everett for their effective teachings and course management. Their valuable teaching and support contributed to the desired result of this project. I am also thankful for my family , friends, course calleagues and mentors for their guidance and citical insights.

# References

-  Core Programming : Lectures and Practicals attended at University of Aberdeen - CS5076 ( Introduction to programming )
-  Python for Everybody - Dr. Charles R Severance link - https://www.py4e.com/
-  O'Reilly - Think Python by Allen B. Downey link- https://allendowney.github.io/ThinkPython/
-  Clean Code by Robert C. Martin for writing readable, maintainable, and robust code (Designing Approach and Organising code) link - https://github.com/Gatjuat-Wicteat-Riek/clean-code-book/blob/master/Clean%20Code%20(%20PDFDrive.com%20).pdf
-  Crash course - https://www.coursera.org/specializations/python
-  assignment.pdf: Task.7 - https://www.markdownguide.org/basic-syntax/
-  How_to_run_code.pdf: - Course Material
