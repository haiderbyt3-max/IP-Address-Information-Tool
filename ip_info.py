
import ipaddress
import socket
import json
import urllib.request
import urllib.error


def advanced_analysis(ip):

    print("\n" + "=" * 55)
    print("              ADVANCED IP ANALYSIS")
    print("=" * 55)

    print(f"IP Address       : {ip}")
    print(f"IP Version       : IPv{ip.version}")
    print(f"Private IP       : {ip.is_private}")
    print(f"Global/Public IP : {ip.is_global}")
    print(f"Loopback IP      : {ip.is_loopback}")
    print(f"Multicast IP     : {ip.is_multicast}")
    print(f"Reserved IP      : {ip.is_reserved}")
    print(f"Link Local IP    : {ip.is_link_local}")

    print(f"Integer Value    : {int(ip)}")

    if ip.version == 4:
        binary = ".".join(
            format(int(part), "08b")
            for part in str(ip).split(".")
        )
    else:
        binary = format(int(ip), "0128b")

    print(f"Binary           : {binary}")

    try:
        hostname = socket.gethostbyaddr(str(ip))[0]
        print(f"Hostname         : {hostname}")
    except (socket.herror, socket.gaierror, OSError):
        print("Hostname         : Not available")

    print("=" * 55)


def online_lookup(ip):

    if not ip.is_global:
        print("\nOnline lookup is available only for public global IPs.")
        return

    print("\nConnecting to IP Geolocation API...")

    url = f"https://ipwho.is/{ip}"

    try:
        request = urllib.request.Request(
            url,
            headers={"User-Agent": "Python-Complete-IP-Analyzer/1.0"}
        )

        with urllib.request.urlopen(request, timeout=12) as response:
            data = json.loads(response.read().decode("utf-8"))

        if not data.get("success"):
            print("\n[API ERROR]", data.get("message", "Lookup failed"))
            return

        print("\n" + "=" * 55)
        print("             ONLINE IP LOOKUP")
        print("=" * 55)

        print(f"IP Address       : {data.get('ip', 'N/A')}")
        print(f"Country          : {data.get('country', 'N/A')}")
        print(f"Region           : {data.get('region', 'N/A')}")
        print(f"City             : {data.get('city', 'N/A')}")
        print(f"Postal Code      : {data.get('postal', 'N/A')}")
        print(f"Continent        : {data.get('continent', 'N/A')}")

        location = data.get("latitude"), data.get("longitude")

        print(f"Coordinates      : {location[0]}, {location[1]}")

        timezone = data.get("timezone") or {}
        print(f"Timezone         : {timezone.get('id', 'N/A')}")
        print(f"UTC Offset       : {timezone.get('utc', 'N/A')}")

        connection = data.get("connection") or {}

        print(f"ISP              : {connection.get('isp', 'N/A')}")
        print(f"Organization     : {connection.get('org', 'N/A')}")
        print(f"ASN              : {connection.get('asn', 'N/A')}")
        print(f"Domain           : {connection.get('domain', 'N/A')}")

        print("-" * 55)
        print("Note: Geolocation is approximate, not an exact address.")
        print("=" * 55)

    except urllib.error.HTTPError as error:
        print(f"\n[HTTP ERROR] Status code: {error.code}")

    except urllib.error.URLError:
        print("\n[NETWORK ERROR] Check your internet connection.")

    except TimeoutError:
        print("\n[ERROR] API request timed out.")

    except (json.JSONDecodeError, KeyError):
        print("\n[ERROR] Invalid API response.")

    except Exception as error:
        print(f"\n[ERROR] {error}")


def main():

    print("=" * 55)
    print("             COMPLETE IP ANALYZER")
    print("=" * 55)

    while True:

        ip_input = input(
            "\nEnter IP Address (or 'exit' to quit): "
        ).strip()

        if ip_input.lower() == "exit":
            print("\nThank you for using Complete IP Analyzer!")
            print("Program closed successfully.")
            break

        try:
            interface = ipaddress.ip_interface(ip_input)
            ip = interface.ip

            advanced_analysis(ip)

            print(f"\nNetwork Address  : {interface.network.network_address}")
            print(f"Subnet Mask      : {interface.network.netmask}")
            print(f"Prefix Length    : /{interface.network.prefixlen}")

            if ip.version == 4:
                print(
                    f"Broadcast Address: "
                    f"{interface.network.broadcast_address}"
                )

            online_lookup(ip)

        except ValueError:
            print("\n[ERROR] Invalid IP Address or CIDR notation.")
            print("Example: 8.8.8.8 or 192.168.1.10/24")

        except KeyboardInterrupt:
            print("\n\nProgram stopped by user.")
            break


if __name__ == "__main__":
    main()
