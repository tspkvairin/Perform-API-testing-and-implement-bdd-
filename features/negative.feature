Feature: Negative API scenarios (httpbin)

  Scenario: Bearer auth fails without token
    Given base url is "https://httpbin.org"
    When I send GET request to "/bearer"
    Then response status should be 401

  Scenario: Invalid path returns 404
    Given base url is "https://httpbin.org"
    When I send GET request to "/not-real-endpoint-xyz"
    Then response status should be 404

  Scenario: Invalid JSON should not appear as parsed json
    Given base url is "https://httpbin.org"
    And I set header "Content-Type" to "application/json"
    When I send POST request to "/post" with raw body "{bad json"
    Then response status should be 200
    And json field "json" should be null

  Scenario: Wrong Content-Type puts payload into data not json
    Given base url is "https://httpbin.org"
    And I set header "Content-Type" to "text/plain"
    When I send POST request to "/post" with raw body "{\"x\":1}"
    Then response status should be 200
    And json field "json" should be null
