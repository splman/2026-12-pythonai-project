Feature: Pylint launcher

  Scenario: Pylint findings produce a failing launcher status
    Given Pylint reports exit status 8
    When the Pylint launcher runs
    Then the Pylint launcher returns exit status 8
