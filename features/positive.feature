Feature: Positive API scenarios (httpbin)

  Scenario: GET /get returns 200 and contains url
    Given base url is "https://httpbin.org"
    When I send GET request to "/get"
    Then response status should be 200
    And json field "url" should exist

  Scenario: POST /post with JSON echoes same data
    Given base url is "https://httpbin.org"
    And I set header "Content-Type" to "application/json"
    When I send POST request to "/post" with json:
      """
      {"name":"Gulya","role":"student"}
      """
    Then response status should be 200
    And json path "json.name" should be "Gulya"

  Scenario: PUT /put echoes updated status
    Given base url is "https://httpbin.org"
    And I set header "Content-Type" to "application/json"
    When I send PUT request to "/put" with json:
      """
      {"status":"updated"}
      """
    Then response status should be 200
    And json path "json.status" should be "updated"

  Scenario: Bearer auth works with token
    Given base url is "https://httpbin.org"
    And I set header "Authorization" to "Bearer mytoken123"
    When I send GET request to "/bearer"
    Then response status should be 200
    And json path "authenticated" should be true
