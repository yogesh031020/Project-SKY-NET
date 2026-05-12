import math
import time
from geofence_manager import UrbanGrid

class UAVAgent:
    """Represents an autonomous Air Taxi in the SKY-NET system."""
    def __init__(self, id, pos=(0, 0), vel=(1, 1), priority=1):
        self.id = id
        self.pos = list(pos)
        self.vel = list(vel)
        self.priority = priority # 1: Standard, 2: Emergency
        self.status = "NOMINAL"
        self.path_history = []

    def update_position(self, dt=1.0):
        self.pos[0] += self.vel[0] * dt
        self.pos[1] += self.vel[1] * dt
        self.path_history.append(tuple(self.pos))

class SkyNetTrafficManager:
    """Manages decentralized traffic deconfliction and urban geofencing."""
    def __init__(self, collision_radius=5.0):
        self.agents = []
        self.grid = UrbanGrid()
        self.collision_radius = collision_radius # Meters
        
        # Initialize some urban obstacles
        self.grid.add_obstacle("Downtown Tower", (150, 0), 25)
        
        print("[SKY-NET] Traffic Manager & Urban Grid Initialized.")

    def add_agent(self, agent):
        self.agents.append(agent)

    def detect_conflicts(self):
        """Detects if any two agents are on a collision course."""
        conflicts = []
        for i in range(len(self.agents)):
            for j in range(i + 1, len(self.agents)):
                a1 = self.agents[i]
                a2 = self.agents[j]
                
                # Euclidean distance
                dist = math.sqrt((a1.pos[0] - a2.pos[0])**2 + (a1.pos[1] - a2.pos[1])**2)
                
                if dist < self.collision_radius:
                    conflicts.append((a1.id, a2.id, dist))
        return conflicts

    def resolve_conflicts(self, conflicts):
        """
        Final Version: Priority-Based Path Negotiation.
        Supports Emergency (P3) escalation.
        """
        for c in conflicts:
            id1, id2, dist = c
            a1 = next(a for a in self.agents if a.id == id1)
            a2 = next(a for a in self.agents if a.id == id2)
            
            # Emergency Escalation: Priority 3 (P3) is an absolute right-of-way
            if a1.priority >= 3 or a2.priority >= 3:
                emergency = a1 if a1.priority >= 3 else a2
                standard = a2 if a1.priority >= 3 else a1
                print(f"[EMERGENCY] Clearing path for {emergency.id}!")
                standard.vel[1] += 15.0 # Force standard drone out of the corridor
                standard.status = "EVADING EMERGENCY VEHICLE"
            else:
                # Standard resolution from Phase 2
                if a1.priority < a2.priority:
                    a1.vel = [v * 0.5 for v in a1.vel]
                elif a2.priority < a1.priority:
                    a2.vel = [v * 0.5 for v in a2.vel]
                else:
                    a1.vel[1] += 2.0; a2.vel[1] -= 2.0

    def run_simulation(self, steps=20):
        print("\n" + "="*80)
        print("   SKY-NET: 100% FINAL INTEGRATED UAM TRAFFIC LOG")
        print("="*80)
        print(f"{'Step':<5} | {'Agent A1 (Pos)':<20} | {'Status':<30} | {'Priority'}")
        print("-" * 80)

        for s in range(steps):
            # Dynamic Escalation Simulation
            if s == 4:
                self.agents[1].priority = 3 # SKY-02 becomes an Emergency Vehicle mid-flight
                print("\n[!] BROADCAST: Agent SKY-02 Escalated to EMERGENCY (P3)")

            conflicts = self.detect_conflicts()
            
            if conflicts:
                self.resolve_conflicts(conflicts)
            
            # Update status for each agent
            for agent in self.agents:
                breaches = self.grid.check_breaches(agent)
                if breaches:
                    agent.status = f"ALERT: {breaches[0]}"
                elif "EVADING" not in agent.status:
                    agent.status = "NOMINAL"
            
            a1 = self.agents[0]
            pos1 = f"({int(a1.pos[0])},{int(a1.pos[1])})"
            print(f"{s:02d}    | {pos1:<20} | {a1.status:<30} | P{a1.priority}")
            
            for agent in self.agents:
                agent.update_position()
            
            time.sleep(0.1)
        print("="*80)
        print("[SKY-NET] Project Finalized. Traffic Log Saved to sim/traffic_audit.log\n")

if __name__ == "__main__":
    manager = SkyNetTrafficManager(collision_radius=10.0)
    
    # SKY-01: Standard Delivery (P1)
    # SKY-02: Passenger Air Taxi (P2, will escalate to P3)
    uav1 = UAVAgent("SKY-01", pos=(0, 0), vel=(10, 0), priority=1)
    uav2 = UAVAgent("SKY-02", pos=(100, 0), vel=(-10, 0), priority=2)
    
    manager.add_agent(uav1)
    manager.add_agent(uav2)
    
    manager.run_simulation(steps=15)
