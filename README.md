# Network Security & Firewall Management

Educational cybersecurity lab project demonstrating:

- Password Strength Checker
- Local Brute-Force Attack Simulation
- Local Dictionary Attack Simulation
- Password Salting & Hashing
- Firewall Rule Simulation
- Security Recommendations

## Requirements

- Python 3.9+
- No external Python packages are required.

## Run

```bash
python src/main.py
```

Choose an option from the menu.

## Project Structure

```text
Network-Security-Firewall-Management/
├── README.md
├── requirements.txt
├── src/
│   ├── main.py
│   ├── password_checker.py
│   ├── brute_force.py
│   ├── dictionary_attack.py
│   ├── hashing.py
│   └── firewall.py
├── data/
│   └── passwords.txt
├── screenshots/
└── report/
```

## Safety

The attack simulations are intentionally limited to locally defined passwords and a local wordlist. They do not connect to or attack real systems.
