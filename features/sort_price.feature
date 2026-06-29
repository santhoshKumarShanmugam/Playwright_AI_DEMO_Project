@sort_price @regression @smoke
Feature: Sort Products by Price Low to High
  As a customer, I want to sort products by price from low to high
  so that I can easily find affordable products first.

  Background:
    Given User navigates to the Saucedemo login page
    When User logs in with valid credentials
    Then User should be redirected to the inventory page

  # AC1: Sort Dropdown Visibility and Accessibility

  @ac1 @dropdown_visible
  Scenario: Sort dropdown should be visible on products page
    When User is on the products page
    Then The sort dropdown should be visible and accessible

  @ac1 @dropdown_option
  Scenario: Sort dropdown should contain Price low to high option
    When User is on the products page
    Then The sort dropdown should contain option "Price (low to high)" with value "lohi"

  @ac1 @dropdown_enabled
  Scenario: Sort dropdown should be enabled and interactive
    When User is on the products page
    Then The sort dropdown should be enabled and clickable

  # AC2: Sorting Functionality by Price (Low to High)

  @ac2 @sort_ascending
  Scenario: Products should be sorted in ascending price order after selection
    When User is on the products page
    And User selects sort option "lohi"
    Then Products should be sorted by price in ascending order

  @ac2 @lowest_first
  Scenario: Lowest price product should appear first after sorting
    When User is on the products page
    And User selects sort option "lohi"
    Then The first product should have the lowest price

  @ac2 @highest_last
  Scenario: Highest price product should appear last after sorting
    When User is on the products page
    And User selects sort option "lohi"
    Then The last product should have the highest price

  @ac2 @all_products_present
  Scenario: All products should be displayed after sorting
    When User is on the products page
    And User notes the total product count
    And User selects sort option "lohi"
    Then The total product count should remain the same

  # AC3: Correct Price Order Verification

  @ac3 @pairwise_check
  Scenario: Each product price should be less than or equal to the next
    When User is on the products page
    And User selects sort option "lohi"
    Then Each product price should be less than or equal to the next product price

  @ac3 @currency_ignored
  Scenario: Price sorting should work correctly ignoring currency symbols
    When User is on the products page
    And User selects sort option "lohi"
    Then All prices should be extracted as numeric values without currency symbols
    And Products should be sorted by price in ascending order
