def normalize_ip(ip):
    return ip.strip()


class Firewall:
    def __init__(self):
        self.rules = []

    def add_rule(self, source_ip, action, description):
        self.rules.append({
            "source": normalize_ip(source_ip),
            "action": action.upper(),
            "description": description
        })

    def check_ip(self, source_ip):
        source_ip = normalize_ip(source_ip)

        for rule in self.rules:
            if rule["source"] == source_ip:
                return rule["action"], rule["description"]

        return "ALLOW", "No matching blocking rule."

    def show_rules(self):
        if not self.rules:
            print("No firewall rules configured.")
            return

        print("\nFirewall Rules")
        print("-" * 60)
        for index, rule in enumerate(self.rules, start=1):
            print(
                "{}. {} -> {} | {}".format(
                    index,
                    rule["source"],
                    rule["action"],
                    rule["description"]
                )
            )


def run():
    firewall = Firewall()

    # Sample educational rules
    firewall.add_rule("192.168.1.100", "BLOCK", "Known suspicious source")
    firewall.add_rule("10.0.0.50", "BLOCK", "Unauthorized device")

    while True:
        print("\nFIREWALL RULE SIMULATION")
        print("1. Show rules")
        print("2. Check source IP")
        print("3. Add blocking rule")
        print("4. Return to main menu")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            firewall.show_rules()

        elif choice == "2":
            ip = input("Enter source IP: ")
            action, reason = firewall.check_ip(ip)
            print("\nDecision:", action)
            print("Reason:", reason)

        elif choice == "3":
            ip = input("Enter IP to block: ")
            description = input("Enter reason: ")
            firewall.add_rule(ip, "BLOCK", description)
            print("Blocking rule added.")

        elif choice == "4":
            break

        else:
            print("Invalid option.")
