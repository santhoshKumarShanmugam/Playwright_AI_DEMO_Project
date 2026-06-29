@checkout @smoke
Feature: Checkout Process on Saucedemo

  Background:
    Given User navigates to the Saucedemo login page
    When User logs in with valid credentials
    And User adds "Sauce Labs Backpack" to cart
    Then User should be redirected to the inventory page

  @checkout_flow
  Scenario: User should be able to complete checkout process
    When User clicks on the cart
    Then User should be redirected to cart page
    When User clicks on the checkout button
    Then User should be redirected to checkout information page
    When User enters checkout information
      | firstName  | John       |
      | lastName   | Doe        |
      | postalCode | 12345      |
    And User clicks on the continue button
    Then User should be redirected to checkout overview page
    When User clicks on the finish button
    Then User should see order confirmation

  @checkout_validation
  Scenario: User should see error when first name is missing
    When User clicks on the cart
    Then User should be redirected to cart page
    When User clicks on the checkout button
    Then User should be redirected to checkout information page
    When User enters last name "Doe"
    And User enters postal code "12345"
    And User clicks on the continue button
    Then User should see error message "First Name is required"

  @checkout_validation
  Scenario: User should see error when postal code is missing
    When User clicks on the cart
    Then User should be redirected to cart page
    When User clicks on the checkout button
    Then User should be redirected to checkout information page
    When User enters first name "John"
    And User enters last name "Doe"
    And User clicks on the continue button
    Then User should see error message "Postal Code is required"
