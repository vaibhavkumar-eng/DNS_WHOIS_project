
# Domain Intelligence – DNS & WHOIS Information Gathering Tool

## Project Overview

Domain Intelligence is a Python-based cybersecurity application designed to retrieve DNS records, IP addresses, and WHOIS registration information for a given domain.

The application provides a graphical user interface and allows users to export collected information into text reports.

## Features

- DNS record lookup
- IPv4 address detection
- IPv6, MX, NS, TXT and CNAME record retrieval
- WHOIS information gathering
- Graphical user interface using Tkinter
- Export results as text reports
- Background processing using Python threading

## Technologies Used

- Python
- Tkinter
- dnspython
- python-whois
- Socket programming

## Installation

1. Clone the repository.
2. Create a virtual environment:

   python -m venv venv

3. Activate it:

   venv\Scripts\activate

4. Install dependencies:

   pip install -r requirements.txt

5. Run the application:

   python app.py

## Project Structure

DNS_WHOIS_Gathering_Tool/
│
├── main.py
├── app.py
├── requirements.txt
├── README.md
└── venv/

## Usage

1. Launch the application.
2. Enter a domain name.
3. Click Search Domain.
4. View DNS and WHOIS information.
5. Export the results as a text report.

## Disclaimer

This project is developed for educational and authorized cybersecurity research purposes.
