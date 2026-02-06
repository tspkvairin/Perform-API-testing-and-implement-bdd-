Feature: Edge and boundary API scenarios (httpbin)

  Scenario: Empty JSON payload is accepted
    Given base url is "https://httpbin.org"
    And I set header "Content-Type" to "application/json"
    When I send POST request to "/post" with json:
      """
      {}
      """
    Then response status should be 200
    And json path "json" should be {}

  Scenario: Very large payload is accepted
    Given base url is "https://httpbin.org"
    And I set header "Content-Type" to "application/json"
    And I generate large json payload of size 100000
    When I send POST request to "/post" with generated json
    Then response status should be 200
    And json field "json" should exist

  Scenario: Rapid repeated requests simulate rate testing
    Given base url is "https://httpbin.org"
    When I send GET request to "/get" 20 times quickly
    Then all responses should have status 200

  Scenario: Delay endpoint responds successfully
    Given base url is "https://httpbin.org"
    When I send GET request to "/delay/2"
    Then response status should be 200
