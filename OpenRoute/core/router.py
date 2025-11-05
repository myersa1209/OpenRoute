# Router logic
"""
Router logic for OpenRoute
"""

from core import network
from config import settings
import time

class Route:
    """
    Represents a single network route
    """
    def __init__(self, destination: str):
        self.destination = destination
        self.status = "Unknown"
        self.hops = []

    def test_route(self):
        """
        Tests connectivity to the destination using ping and traceroute
        """
        print(f"Testing route to {self.destination}...")
        
        if network.ping(self.destination):
            self.status = "Reachable"
        else:
            self.status = "Unreachable"
        
        self.hops = network.traceroute(self.destination)
        return self.status, self.hops


class Router:
    """
    Manages multiple network routes
    """
    def __init__(self):
        self.routes = []

    def add_route(self, destination: str):
        route = Route(destination)
        self.routes.append(route)
        print(f"Route added: {destination}")

    def test_all_routes(self):
        """
        Test all routes and return results
        """
        results = {}
        for route in self.routes:
            status, hops = route.test_route()
            results[route.destination] = {
                "status": status,
                "hops": hops
            }
            time.sleep(1)  # Small delay between tests
        return results

    def show_routes(self):
        """
        Display all routes and their statuses
        """
        for route in self.routes:
            print(f"Destination: {route.destination}")
            print(f"Status: {route.status}")
            print(f"Hops: {route.hops}\n")
