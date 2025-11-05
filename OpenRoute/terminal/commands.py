# Terminal commands
"""
Terminal commands for OpenRoute
"""

from core.router import Router
from core.utils import log_message, format_hops

# Create a global Router instance
router = Router()

def add_route(destination: str):
    """
    Adds a new route to the router
    """
    router.add_route(destination)
    log_message(f"Route added: {destination}")
    print(f"Route to {destination} added successfully.")


def show_routes():
    """
    Displays all routes and their current status
    """
    if not router.routes:
        print("No routes available.")
        return
    
    print("\nCurrent Routes:")
    for route in router.routes:
        print(f"Destination: {route.destination}")
        print(f"Status: {route.status}")
        print(f"Hops: {format_hops(route.hops)}\n")


def test_route(destination: str):
    """
    Tests a specific route
    """
    route_found = None
    for route in router.routes:
        if route.destination == destination:
            route_found = route
            break
    
    if not route_found:
        print(f"Route to {destination} not found.")
        return
    
    status, hops = route_found.test_route()
    log_message(f"Route tested: {destination} - Status: {status}")
    print(f"Route to {destination} tested.")
    print(f"Status: {status}")
    print(f"Hops: {format_hops(hops)}\n")


def test_all_routes():
    """
    Tests all routes in the router
    """
    if not router.routes:
        print("No routes to test.")
        return
    
    results = router.test_all_routes()
    for dest, data in results.items():
        log_message(f"Route tested: {dest} - Status: {data['status']}")
        print(f"Destination: {dest}")
        print(f"Status: {data['status']}")
        print(f"Hops: {format_hops(data['hops'])}\n")
