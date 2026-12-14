# Complete IP Analyzer

A Python-based IP analysis and geolocation tool designed to inspect IPv4 and IPv6 addresses, identify network properties, and retrieve approximate geographical information for public IP addresses.

## Overview

Complete IP Analyzer is a command-line cybersecurity project built using Python. It combines local IP analysis with online IP geolocation lookup to provide useful technical and network-related information.

The tool supports continuous IP checking, allowing users to analyze multiple IP addresses in a single session.

## Features

- **IP Validation:** Validates IPv4 and IPv6 addresses.
- **IP Classification:** Identifies private, public, loopback, multicast, reserved, and link-local addresses.
- **Binary Conversion:** Converts IP addresses into binary representation.
- **Integer Conversion:** Displays the integer value of an IP address.
- **Reverse DNS:** Attempts to retrieve the hostname associated with an IP.
- **Network Analysis:** Calculates network address, subnet mask, prefix length, and broadcast address using CIDR notation.
- **IP Geolocation:** Retrieves approximate country, region, and city information.
- **ISP Information:** Displays ISP, organization, ASN, and domain information.
- **Timezone Information:** Displays timezone and UTC offset.
- **Continuous Analysis:** Supports multiple IP lookups until the user exits.

## Technologies Used

- Python 3
- ipaddress
- socket
- json
- urllib
- IPWho.is Geolocation API

## Requirements

- Python 3.12 or later recommended.
- Internet connection for online geolocation.
- No external Python packages required.

## Installation

Clone the repository:

```bash
git clone https://github.com/haiderbyt3-max/IP-Address-Information-Tool.git
```

Navigate to the project directory:

```bash
cd IP-Address-Information-Tool
```

## Usage

Run the program:

```bash
python ip_info.py
```

Enter an IP address when prompted.

Example:

```text
Enter IP Address: 8.8.8.8
```

You can also provide CIDR notation for network calculations:

```text
Enter IP Address: 192.168.1.10/24
```

To close the program, type:

```text
exit
```

## Example Output

```text
IP Address       : 8.8.8.8
IP Version       : IPv4
Private IP       : False
Global/Public IP : True
Loopback IP      : False
Multicast IP     : False
Reserved IP      : False
Link Local IP    : False

Country          : United States
Region           : California
City             : San Jose
ISP              : Google LLC
Organization     : Google LLC
ASN              : 15169
Timezone         : America/Los_Angeles
```

*Geolocation results are approximate and may differ from the actual physical location.*

## API Information

This project uses the IPWho.is API for public IP geolocation.

Website: https://ipwho.is/

Online lookup requires an internet connection. Private and non-global IP addresses are analyzed locally without geolocation lookup.

## Limitations

- IP geolocation does not identify an exact physical address.
- VPNs, proxies, and ISP routing may affect location accuracy.
- Reverse DNS information may not be available for every IP.
- Network calculations without an explicit CIDR prefix use a `/32` default for IPv4 and `/128` for IPv6.

## Project Structure

```text
IP-Address-Information-Tool/
│
├── ip_info.py
├── README.md
└── .gitignore
```

## Author

**Haider Ali**

Python Developer | Ethical Cybersecurity Learner

GitHub: https://github.com/haiderbyt3-max

## License

This project is licensed under the MIT License.