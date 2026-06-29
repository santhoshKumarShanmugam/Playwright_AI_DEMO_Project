@login @smoke
Feature: Login to Saucedemo Application

  Background:
    Given User navigates to the Saucedemo login page

  @positive_login
  Scenario: User should be able to login with valid credentials
    When User enters username "standard_user"
    And User enters password "secret_sauce"
    And User clicks the Login button
    Then User should be redirected to the inventory page
    And User should see products displayed

  @negative_login
  Scenario: User should see error message with invalid password
    When User enters username "standard_user"
    And User enters password "invalid_password"
    And User clicks the Login button
    Then User should see error message "Username and password do not match any user in this service"

  @negative_login
  Scenario: User should see error message with locked out user
    When User enters username "locked_out_user"
    And User enters password "secret_sauce"
    And User clicks the Login button
    Then User should see error message "Sorry, this user has been locked out."

  @validation
  Scenario: User should see error when username is empty
    When User enters password "secret_sauce"
    And User clicks the Login button
    Then User should see error message "Username is required"

  @validation
  Scenario: User should see error when password is empty
    When User enters username "standard_user"
    And User clicks the Login button
    Then User should see error message "Password is required"
