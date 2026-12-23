
import dns.resolver
import socket
import whois

def get_dns_records(domain):
    records = {}
    record_types = ["A", "AAAA", "MX", "NS", "TXT", "CNAME"]

    for record_type in record_types:
        try:
            answers = dns.resolver.resolve(domain, record_type)
            records[record_type] = [answer.to_text() for answer in answers]
        except Exception:
            records[record_type] = ["No record found"]

    return records


def get_ip_address(domain):
    try:
        return socket.gethostbyname_ex(domain)[2]
    except socket.gaierror:
        return ["IP address not found"]


def get_whois_info(domain):
    try:
        data = whois.whois(domain)

        return {
            "Domain": data.domain_name,
            "Registrar": data.registrar,
            "Creation Date": data.creation_date,
            "Expiration Date": data.expiration_date,
            "Name Servers": data.name_servers,
            "Organization": data.org,
            "Country": data.country
        }

    except Exception as error:
        return {"Error": str(error)}


if __name__ == "__main__":
    domain = input("Enter domain name: ").strip()

    print("\n========== DNS LOOKUP RESULTS ==========")
    print("\nIP Addresses:")
    print(get_ip_address(domain))

    dns_records = get_dns_records(domain)

    for record_type, values in dns_records.items():
        print(f"\n{record_type} Records:")
        for value in values:
            print(value)

    print("\n========== WHOIS INFORMATION ==========")

    whois_data = get_whois_info(domain)

    for key, value in whois_data.items():
        print(f"\n{key}: {value}")
