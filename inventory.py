
import json
import csv

# STEP 1: Load server information
def load_servers():
    try:
        with open("servers.json", "r") as file:
            servers = json.load(file)
        return servers

    except FileNotFoundError:
        print("Error: servers.json was not found.")
        return []


# STEP 2: Count running and stopped servers
def count_servers(servers):
    running = 0
    stopped = 0

    for server in servers:
        if server["status"] == "running":
            running += 1
        elif server["status"] == "stopped":
            stopped += 1

    print(f"Servers: {len(servers)}")
    print(f"Running: {running}")
    print(f"Stopped: {stopped}")


# STEP 3: Find servers without an owner tag
def find_missing_owners(servers):
    missing_owners = []

    for server in servers:
        if not server["tags"].get("owner"):
            missing_owners.append(server["name"])

    print("Missing owner tag: " + ", ".join(missing_owners))


# STEP 4: Find servers with high CPU usage
def find_high_cpu(servers):
    high_cpu = []

    for server in servers:
        if server["cpu"] >= 80:
            high_cpu.append(server)

    names = [server["name"] for server in high_cpu]

    print("High CPU (80%+): " + ", ".join(names))

    return high_cpu


# STEP 5: Save flagged servers to CSV
def save_report(high_cpu):
    with open("report.csv", "w", newline="") as file:
        fieldnames = ["name", "env", "status", "cpu"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for server in high_cpu:
            writer.writerow({
                "name": server["name"],
                "env": server["env"],
                "status": server["status"],
                "cpu": server["cpu"]
            })

    print("Report saved to report.csv")


# Run the five functions in order
if __name__ == "__main__":
    servers = load_servers()

    if servers:
        count_servers(servers)
        find_missing_owners(servers)
        high_cpu_servers = find_high_cpu(servers)
        save_report(high_cpu_servers)
