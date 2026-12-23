
import dns.resolver
import socket
import whois

def get_dns_records(domain):
    records = {}
    record_types = ["A", "AAAA", "MX", "NS", "TXT", "CNAME"]

    for record_type in record_types:
        try:
