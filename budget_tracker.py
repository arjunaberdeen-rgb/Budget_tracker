"""
Personal Budget Tracker

A console-based application for managing personal income and expenses.
Transactions are stored in memory and can be categorized, listed, deleted,
and summarized by category or overall financial position.

Author: Arun Dangwal
Version: 1.0
Python: 3.6+
"""

import sys

# ============================================================================
# CONSTANTS & CONFIGURATION
# ============================================================================

MENU_OPTIONS = {
    '1': 'Add Income',
    '2': 'Add Expense',
    '3': 'List Transactions',
    '4': 'Delete Transaction',
    '5': 'View Overall Summary',
    '6': 'View Summary by Category',
    '7': 'Exit'
}

TRANSACTION_TYPES = {
    '1': 'Income',
    '2': 'Expense'
}

# Validation limits for transaction amounts
MAX_TRANSACTION_AMOUNT = 1000000.00  # £1 million maximum
MIN_TRANSACTION_AMOUNT = 0.01        # 1 penny minimum

# Global list to store all transaction records
transactions = []


# ============================================================================
# INPUT VALIDATION
# ============================================================================

def get_valid_amount(transaction_type):
    """
    Prompt user for a valid positive amount within acceptable limits.
    
    Parameters:
        transaction_type (str): Either 'Income' or 'Expense' for display.
    
    Returns:
        float or None: Valid amount if successful, None if invalid input.
    """
    try:
        amount_input = input(f"Enter {transaction_type.lower()} amount: ")
        amount = float(amount_input)
        
        if amount <= 0:
            print("Invalid amount. Please enter a positive number.")
            return None
    
        if amount < MIN_TRANSACTION_AMOUNT:
            print(f"Amount too small. Minimum amount is £{MIN_TRANSACTION_AMOUNT:.2f}.")
            return None
        
        if amount > MAX_TRANSACTION_AMOUNT:
            print(f"Amount too large. Maximum amount is £{MAX_TRANSACTION_AMOUNT:,.2f}.")
            return None
        
        return amount
        
    except ValueError:
        print("Invalid amount. Please enter a positive number.")
        return None


def get_valid_transaction_index(transactions):
    """
    Prompt user for a valid transaction number to delete.
    
    Parameters:
        transactions (list): The list of all transactions.
    
    Returns:
        int or None: Valid index (0-based) if successful, None if cancelled.
    """
    while True:
        try:
            choice_input = input("Enter the number of transaction to delete (0 to cancel): ")
            choice = int(choice_input)

            if choice == 0:
                print("Deletion cancelled.")
                return None

            if 1 <= choice <= len(transactions):
                return choice - 1  # Convert to 0-based index
            else:
                print(f"Error: Number must be between 1 and {len(transactions)}.")

        except ValueError:
            print("Invalid input. Please enter a valid number.")


# ============================================================================
# FORMATTING & DISPLAY
# ============================================================================

def currency(amount):
    """
    Format a numeric amount as a currency string in GBP.
    
    Parameters:
        amount (float): The numeric amount to format.
    
    Returns:
        str: Formatted currency string (e.g., '£1,234.56').
    """
    return f"£{amount:,.2f}"


def display_menu():
    """
    Display the main menu options for the Personal Budget Tracker.
    
    Parameters:
        None
    
    Returns:
        None
    """
    print("\n--- Personal Budget Tracker ---")
    for key, value in MENU_OPTIONS.items():
        print(f"{key}. {value}")
    print("-" * 35)

def format_transaction(index, transaction):
    """
    Format a single transaction for display.
    
    Parameters:
        index (int): The 1-based transaction number.
        transaction (dict): The transaction dictionary.
    
    Returns:
        str: Formatted transaction string.
    """
    amount_str = currency(transaction['amount'])
    return (f"{index}. [{transaction['type']}] - {amount_str} - "
            f"{transaction['description']} (Category: {transaction['category']})")


def print_overall_summary(summary_data):
    """
    Print a formatted overall financial summary.
    
    Parameters:
        summary_data (dict): Dictionary containing 'income', 'expenses', and 'net_balance'.
    
    Returns:
        None
    """
    print("\n--- Overall Financial Summary ---")
    print(f"Total Income:   {currency(summary_data['income'])}")
    print(f"Total Expenses: {currency(summary_data['expenses'])}")
    print(f"Net Balance:    {currency(summary_data['net_balance'])}")


def print_category_summary(category_totals):
    """
    Print formatted expenses by category.
    
    Parameters:
        category_totals (dict): Dictionary mapping categories to total amounts.
    
    Returns:
        None
    """
    print("\n--- Expenses by Category ---")
    for category, total in category_totals.items():
        print(f"{category}: {currency(total)}")
    print("----------------------------")


# ============================================================================
# TRANSACTION OPERATIONS
# ============================================================================

def add_transaction(current_transaction, transaction_type):
    """
    Add a new transaction (income or expense) to the transactions list.
    
    Parameters:
        current_transaction (list): The list of all transactions.
        transaction_type (str): Either 'Income' or 'Expense'.
    
    Returns:
        None
    """
    print(f"\nAdding {transaction_type}:")

    # Get and validate amount
    amount = get_valid_amount(transaction_type)
    if amount is None:
        return
    
    # Get description and category
    description = input("Enter description: ")
    category = input("Enter category (e.g., Salary, Shopping, Food or Transport): ")

    # Create and store transaction
    new_transaction = {
        "type": transaction_type,
        "amount": amount,
        "description": description,
        "category": category
    }

    current_transaction.append(new_transaction)
    print(f"\n{transaction_type} of {currency(amount)} added.")


def list_transactions(transactions):
    """
    Display all transactions in a numbered list format.
    
    Parameters:
        transactions (list): The list of all transaction dictionaries.
    
    Returns:
        None
    """
    if not transactions:
        print("\nNo transactions found.")
        return

    print("\n--- All Transactions ---")
    for index, transaction in enumerate(transactions, start=1):
        print(format_transaction(index, transaction))

def delete_transaction(transactions):
    """
    Delete a transaction from the list by its number.
    
    Parameters:
        transactions (list): The list of all transaction dictionaries.
    
    Returns:
        None
    """
    list_transactions(transactions)
    
    if not transactions:
        return
    
    # Get valid index from user
    index_to_delete = get_valid_transaction_index(transactions)
    if index_to_delete is None:
        return

    # Remove and confirm
    deleted = transactions.pop(index_to_delete)
    print(f"\nDeleted transaction {index_to_delete + 1}: [{deleted['type']}] "
          f"{currency(deleted['amount'])} {deleted['description']}.")



# ============================================================================
# SUMMARY & REPORTING
# ============================================================================

def calculate_summary(transactions):
    """
    Compute total income, total expenses, and net balance from transactions.
    
    Parameters:
        transactions (list): The list of all transaction dictionaries.
    
    Returns:
        dict: Dictionary with keys 'income', 'expenses', and 'net_balance'.
    """
    total_income = 0
    total_expenses = 0

    for transaction in transactions:
        if transaction['type'] == "Income":
            total_income += transaction['amount']
        elif transaction['type'] == "Expense":
            total_expenses += transaction['amount']
    
    return {
        "income": total_income,
        "expenses": total_expenses,
        "net_balance": total_income - total_expenses
    }

def calculate_category_totals(transactions):
    """
    Calculate total expenses for each category.
    
    Parameters:
        transactions (list): The list of all transaction dictionaries.
    
    Returns:
        dict: Dictionary mapping category names to total amounts.
    """
    category_totals = {}
    
    for transaction in transactions:
        if transaction['type'] == "Expense":
            category = transaction['category']
            amount = transaction['amount']
            
            if category in category_totals:
                category_totals[category] += amount
            else:
                category_totals[category] = amount
    
    return category_totals


def print_summary_by_category(transactions):
    """
    Print a breakdown of total expenses by category.
    
    Parameters:
        transactions (list): The list of all transaction dictionaries.
    
    Returns:
        None
    """
    if not any(t['type'] == 'Expense' for t in transactions):
        print("\nNo expenses found to summarise by category.")
        return

    category_totals = calculate_category_totals(transactions)
    print_category_summary(category_totals)


# ============================================================================
# MENU HANDLERS
# ============================================================================

def handle_add_income(transactions):
    """Handle menu option 1: Add Income."""
    add_transaction(transactions, "Income")


def handle_add_expense(transactions):
    """Handle menu option 2: Add Expense."""
    add_transaction(transactions, "Expense")


def handle_list_transactions(transactions):
    """Handle menu option 3: List Transactions."""
    list_transactions(transactions)


def handle_delete_transaction(transactions):
    """Handle menu option 4: Delete Transaction."""
    delete_transaction(transactions)


def handle_overall_summary(transactions):
    """Handle menu option 5: View Overall Summary."""
    summary = calculate_summary(transactions)
    print_overall_summary(summary)


def handle_category_summary(transactions):
    """Handle menu option 6: View Summary by Category."""
    print_summary_by_category(transactions)


def handle_exit():
    """Handle menu option 7: Exit."""
    print("\nExiting Budget Tracker. Goodbye!")
    sys.exit(0)


# ============================================================================
# MAIN APPLICATION
# ============================================================================

def application_loop(transactions):
    """
    Main control loop for the Budget Tracker application.
    Continuously displays menu and processes user choices until exit.
    
    Parameters:
        transactions (list): The list of all transaction dictionaries.
    
    Returns:
        None
    """
    # Map menu choices to handler functions
    menu_handlers = {
        '1': handle_add_income,
        '2': handle_add_expense,
        '3': handle_list_transactions,
        '4': handle_delete_transaction,
        '5': handle_overall_summary,
        '6': handle_category_summary,
        '7': handle_exit
    }
    
    while True:
        display_menu()
        choice = input("Please enter your choice (1-7): ")

        handler = menu_handlers.get(choice)
        if handler:
            # Call the appropriate handler function
            if choice == '7':
                handler()
            else:
                handler(transactions)
        else:
            print("\nInvalid choice. Please enter a number between 1 and 7.")


# Start the main application loop
if __name__ == "__main__":
    application_loop(transactions)

