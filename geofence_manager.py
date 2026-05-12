import math

class Geofence:
    """Represents a circular No-Fly Zone (NFZ) or Obstacle in the urban grid."""
    def __init__(self, name, center, radius):
        self.name = name
        self.center = center # (x, y)
        self.radius = radius

    def is_inside(self, pos):
        """Checks if a given position is inside the geofence."""
        dist = math.sqrt((pos[0] - self.center[0])**2 + (pos[1] - self.center[1])**2)
        return dist < self.radius

class UrbanGrid:
    """Manages the 3D Urban Corridors and Geofences."""
    def __init__(self):
        self.obstacles = [] # List of Geofence objects
        self.flight_corridor = {"y_min": -50, "y_max": 50} # Standard altitude/lane

    def add_obstacle(self, name, center, radius):
        self.obstacles.append(Geofence(name, center, radius))

    def check_breaches(self, agent):
        """Checks if an agent has breached any geofence or left the corridor."""
        breaches = []
        
        # Check NFZs
        for obs in self.obstacles:
            if obs.is_inside(agent.pos):
                breaches.append(f"NFZ BREACH: {obs.name}")
        
        # Check Corridor Limits
        if agent.pos[1] < self.flight_corridor["y_min"] or agent.pos[1] > self.flight_corridor["y_max"]:
            breaches.append("CORRIDOR DEVIATION")
            
        return breaches

if __name__ == "__main__":
    # Test Geofencing logic
    grid = UrbanGrid()
    grid.add_obstacle("Sky-Tower A", (100, 0), 20)
    
    # Mock drone at (90, 0) - Should be inside
    test_pos = (90, 0)
    dist = math.sqrt((test_pos[0] - 100)**2 + (test_pos[1] - 0)**2)
    print(f"Distance to Obstacle: {dist}m | Radius: 20m")
    print(f"Breach Detected: {dist < 20}")
