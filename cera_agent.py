class CampusEmergencyAgent:

    def __init__(self):
        self.state = "IDLE"

    def handle_event(self, event):
        print(f"Current State: {self.state}")

        if self.state == "IDLE":
            self.state = "ASSESSING"
            print("Emergency detected. Assessing situation...")

        if self.state == "ASSESSING":
            if event == "MEDICAL_ALERT":
                print("Medical emergency identified.")
            elif event == "FIRE_ALERT":
                print("Fire emergency identified.")
            elif event == "EMERGENCY_ALERT":
                print("General emergency identified.")
            elif event == "POWER_FAILURE":
                print("Power failure detected.")

            self.state = "RESPONDING"

        if self.state == "RESPONDING":
            print("Alerting appropriate authorities...")
            self.state = "RESOLVED"

        if self.state == "RESOLVED":
            print("Emergency resolved. Returning to idle.")
            self.state = "IDLE"


# Testing the agent
agent = CampusEmergencyAgent()
agent.handle_event("FIRE_ALERT")