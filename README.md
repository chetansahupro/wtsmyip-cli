# wtsmyip-cli

A lightweight, zero-dependency Python CLI for checking your public IP, looking up any IPv4/IPv6 geolocation, inspecting ASNs, and querying domain WHOIS/RDAP records — powered by [WtsMyIP.com](https://wtsmyip.com).

## Features
- **100% Free & No API Key Required** (`HTTPS: Yes`, `CORS: Yes`, `Auth: No`)
- Dual-stack IPv4 & IPv6 geolocation (City, Region, Country, Postal Code, Coordinates, ISP, ASN)
- Multi-RIR ASN Lookup & Announced Prefixes
- Domain & IP WHOIS/RDAP Lookup

## Usage

```bash
# Check your own public IP
python3 wtsmyip.py

# Lookup any IPv4 or IPv6
python3 wtsmyip.py 8.8.8.8

# Lookup an ASN
python3 wtsmyip.py AS15169

# Lookup Domain WHOIS
python3 wtsmyip.py cloudflare.com
```

## API Endpoints & Docs
- Web UI & Tools: https://wtsmyip.com/tools
- API Documentation & Open Datasets: https://wtsmyip.com/developers
- Bulk IP Lookup (with Map & CSV): https://wtsmyip.com/tools/bulk-ip-lookup

## License
MIT
