
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, filedialog
from datetime import datetime
import threading

from main import get_dns_records, get_ip_address, get_whois_info

BG = "#101522"
PANEL = "#1b2435"
ACCENT = "#38bdf8"
TEXT = "#e5e7eb"
MUTED = "#94a3b8"

root = tk.Tk()
root.title("Domain Intelligence | Cybersecurity Tool")
root.geometry("1050x720")
root.minsize(850, 600)
root.configure(bg=BG)

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "TButton",
    font=("Segoe UI", 11, "bold"),
    padding=10
)

style.configure(
    "TNotebook",
    background=BG,
    borderwidth=0
)

style.configure(
    "TNotebook.Tab",
    background=PANEL,
    foreground=TEXT,
    padding=[20, 10],
    font=("Segoe UI", 10, "bold")
)

style.map(
    "TNotebook.Tab",
    background=[("selected", ACCENT)],
    foreground=[("selected", "#101522")]
)

header = tk.Frame(root, bg=BG)
header.pack(fill="x", padx=30, pady=(25, 10))

tk.Label(
    header,
    text="DOMAIN INTELLIGENCE",
    font=("Segoe UI", 25, "bold"),
    fg=ACCENT,
    bg=BG
).pack(anchor="w")

tk.Label(
    header,
    text="DNS & WHOIS Information Gathering System",
    font=("Segoe UI", 11),
    fg=MUTED,
    bg=BG
).pack(anchor="w", pady=5)

search_frame = tk.Frame(root, bg=PANEL, padx=20, pady=20)
search_frame.pack(fill="x", padx=30, pady=15)

tk.Label(
    search_frame,
    text="ENTER DOMAIN NAME",
    font=("Segoe UI", 10, "bold"),
    fg=TEXT,
    bg=PANEL
).pack(anchor="w")

input_row = tk.Frame(search_frame, bg=PANEL)
input_row.pack(fill="x", pady=(10, 0))

domain_entry = tk.Entry(
    input_row,
    font=("Segoe UI", 14),
    bg="#263247",
    fg="white",
    insertbackground="white",
    relief="flat",
    bd=0
)

domain_entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=12,
    padx=(0, 12)
)

result_frame = tk.Frame(root, bg=PANEL, padx=15, pady=15)
result_frame.pack(fill="both", expand=True, padx=30, pady=10)

notebook = ttk.Notebook(result_frame)
notebook.pack(fill="both", expand=True)

dns_tab = tk.Frame(notebook, bg=PANEL)
whois_tab = tk.Frame(notebook, bg=PANEL)

notebook.add(dns_tab, text="DNS INFORMATION")
notebook.add(whois_tab, text="WHOIS INFORMATION")

dns_output = scrolledtext.ScrolledText(
    dns_tab,
    font=("Consolas", 11),
    bg="#111827",
    fg="#d1fae5",
    insertbackground="white",
    relief="flat",
    wrap="word",
    padx=15,
    pady=15
)

dns_output.pack(fill="both", expand=True, padx=10, pady=10)

whois_output = scrolledtext.ScrolledText(
    whois_tab,
    font=("Consolas", 11),
    bg="#111827",
    fg="#d1fae5",
    insertbackground="white",
    relief="flat",
    wrap="word",
    padx=15,
    pady=15
)

whois_output.pack(fill="both", expand=True, padx=10, pady=10)

status_label = tk.Label(
    root,
    text="READY | Enter a domain to begin",
    font=("Segoe UI", 10),
    fg=ACCENT,
    bg=BG
)

status_label.pack(anchor="w", padx=35, pady=(5, 20))


def export_report():
    dns_data = dns_output.get("1.0", tk.END).strip()
    whois_data = whois_output.get("1.0", tk.END).strip()

    if not dns_data and not whois_data:
        messagebox.showwarning(
            "No Results",
            "Perform a domain search before exporting."
        )
        return

    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")],
        initialfile="domain_report.txt"
    )

    if not file_path:
        return

    try:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write("DOMAIN INTELLIGENCE REPORT\n")
            file.write("=" * 50 + "\n")
            file.write(f"Generated: {datetime.now()}\n\n")
            file.write("DNS INFORMATION\n")
            file.write("=" * 50 + "\n")
            file.write(dns_data + "\n\n")
            file.write("WHOIS INFORMATION\n")
            file.write("=" * 50 + "\n")
            file.write(whois_data)

        messagebox.showinfo(
            "Export Successful",
            "Your report has been saved successfully!"
        )

    except OSError as error:
        messagebox.showerror("Export Error", str(error))


def display_results(domain):
    try:
        ips = get_ip_address(domain)
        dns_records = get_dns_records(domain)
        whois_data = get_whois_info(domain)

        def update_ui():
            dns_output.delete("1.0", tk.END)
            whois_output.delete("1.0", tk.END)

            dns_output.insert(tk.END, f"DOMAIN: {domain}\n")
            dns_output.insert(tk.END, "=" * 55 + "\n\n")

            dns_output.insert(tk.END, "IP ADDRESSES\n")
            dns_output.insert(tk.END, "-" * 35 + "\n")

            for ip in ips:
                dns_output.insert(tk.END, f"  {ip}\n")

            for record_type, values in dns_records.items():
                dns_output.insert(
                    tk.END,
                    f"\n{record_type} RECORDS\n"
                )

                dns_output.insert(tk.END, "-" * 35 + "\n")

                for value in values:
                    dns_output.insert(tk.END, f"  {value}\n")

            whois_output.insert(
                tk.END,
                f"WHOIS INFORMATION: {domain}\n"
            )

            whois_output.insert(tk.END, "=" * 55 + "\n\n")

            for key, value in whois_data.items():
                whois_output.insert(tk.END, f"{key}:\n")
                whois_output.insert(tk.END, f"  {value}\n\n")

            status_label.config(
                text=f"COMPLETED | Results retrieved for {domain}",
                fg="#4ade80"
            )

            search_button.config(
                state="normal",
                text="SEARCH DOMAIN"
            )

        root.after(0, update_ui)

    except Exception as error:
        def show_error():
            messagebox.showerror("Search Error", str(error))

            status_label.config(
                text="ERROR | Search failed",
                fg="#f87171"
            )

            search_button.config(
                state="normal",
                text="SEARCH DOMAIN"
            )

        root.after(0, show_error)


def start_search():
    domain = domain_entry.get().strip().lower()

    if not domain:
        messagebox.showwarning(
            "Missing Domain",
            "Please enter a domain name."
        )
        return

    if " " in domain or "://" in domain or "/" in domain:
        messagebox.showwarning(
            "Invalid Input",
            "Enter a domain such as google.com without a URL or spaces."
        )
        return

    search_button.config(
        state="disabled",
        text="SEARCHING..."
    )

    status_label.config(
        text="SEARCHING | Retrieving DNS and WHOIS data...",
        fg=ACCENT
    )

    dns_output.delete("1.0", tk.END)
    whois_output.delete("1.0", tk.END)

    threading.Thread(
        target=display_results,
        args=(domain,),
        daemon=True
    ).start()


export_button = ttk.Button(
    input_row,
    text="EXPORT REPORT",
    command=export_report
)

export_button.pack(side="right", padx=(10, 0))

search_button = ttk.Button(
    input_row,
    text="SEARCH DOMAIN",
    command=start_search
)

search_button.pack(side="right")

footer = tk.Label(
    root,
    text="DOMAIN INTELLIGENCE TOOL | Educational & Authorized Use Only",
    font=("Segoe UI", 9),
    fg=MUTED,
    bg=BG
)

footer.pack(pady=(0, 12))

domain_entry.bind(
    "<Return>",
    lambda event: start_search()
)

root.mainloop()
