@web @timesheet
Feature: Timesheet basic login
  As an employee,
  I want to login to timesheets,
  So I can log time tracking for work done.

  # The "@" annotations are tags
  # One feature can have multiple scenarios
  # The lines immediately after the feature title are just comments

  Scenario: Home Page
    Given Load the Home page
    When wait for "5" seconds
    Then Page title should be "The Internet"
