import requests
import json

class GetRequester:
    
    def __init__(self, url):
        """
        Initialize GetRequester with a URL.
        
        Args:
            url: String - the endpoint URL to query
        """
        self.url = url
    
    def get_response_body(self):
        """
        Query the endpoint and return the raw response body.
        
        Returns:
            bytes - raw response body content
        """
        # Send HTTP GET request to the URL
        response = requests.get(self.url)
        
        # Return the raw response body (bytes)
        return response.content
    
    def load_json(self):
        """
        Query the endpoint and convert response to JSON.
        
        Returns:
            dict or list - parsed JSON data as Python data structure
        """
        # Get the raw response body
        response_body = self.get_response_body()
        
        # Parse JSON from bytes to Python data structure
        return json.loads(response_body)