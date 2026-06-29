@products @regression @smoke
Feature: Product Operations on Saucedemo

  Background:
    Given User navigates to the Saucedemo login page
    When User logs in with valid credentials
    Then User should be redirected to the inventory page

  @smoke @view_products
  Scenario: User should be able to view all products
    When User is on the products page
    Then User should see list of products
    And User should see at least 6 products displayed

  @smoke @sort_products
  Scenario: User should be able to sort products by name
    When User is on the products page
    And User selects sort option "az"
    Then Products should be sorted by name in ascending order

  @smoke @sort_by_price_low_to_high
  Scenario: User should be able to sort products by price low to high
    When User is on the products page
    And User selects sort option "lohi"
    Then Products should be sorted by price in ascending order

  @smoke @add_to_cart
  Scenario: User should be able to add product to cart
    When User is on the products page
    And User adds "Sauce Labs Backpack" to cart
    Then Cart count should be updated to 1
    And User should see remove button for the products

  @smoke @multiple_add_to_cart
  Scenario: User should be able to add multiple products to cart
    When User is on the products page
    And User adds "Sauce Labs Backpack" to cart
    And User adds "Sauce Labs Bike Light" to cart
    And User adds "Sauce Labs Bolt T-Shirt" to cart
    Then Cart count should be updated to 3

  @smoke @remove_from_cart
  Scenario: User should be able to remove product from inventory
    When User is on the products page
    And User adds "Sauce Labs Backpack" to cart
    And User removes "Sauce Labs Backpack" from cart
    Then Cart count should be updated to 0
