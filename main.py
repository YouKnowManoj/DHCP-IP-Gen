#!/usr/bin/env python3
"""
Just paste your data in the list below and run the script.
"""

entries = [
    ("p001", "PERFIOS-HW-1258",  "2c:65:c1:55:p8:ba",  "192.168.15.14"),
    ("p567", "neha",      "01:02:57:1b:42:f3",  "192.168.15.15"),
]

# output file
OUTPUT_FILE = "dhcpd.conf"


lines = []

for emp_id, name, mac, ip in entries:
    hostname = f"{emp_id}-{name.lower().strip()}-wifi"
    block = f"""host {hostname}{{
    hardware ethernet {mac};
    fixed-address {ip};
}}"""
    lines.append(block)

output = "\n".join(lines) + "\n"

with open(OUTPUT_FILE, "w") as f:
    f.write(output)

print(f"Done! {len(entries)} reservations written to {OUTPUT_FILE}")
# print(f"Deploy: sudo cp {OUTPUT_FILE} /etc/dhcp/dhcpd.conf && sudo systemctl restart isc-dhcp-server")