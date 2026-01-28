Feature: Flipkart search feature

    Scenario: Search with valid product detials
        Given I open the website 
        When I pass the input as "Iphone" and search 
        Then I get results 
    
    Scenario: Validating with invalid product name
        Given I lanch the browser 
        When I enter the text as "sdfghjksdfghjkl34567890" and perform search functionality 
        Then I get error page