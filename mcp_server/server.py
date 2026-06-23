from mcp.server.fastmcp import FastMCP
import whois as python_whois
from Levenshtein import distance
from datetime import datetime
import re
from urllib.parse import urlparse

# Initialize FastMCP server
mcp = FastMCP("security-tools")

# Common brands to check for typosquatting
TOP_BRANDS = [
    "paypal.com", "google.com", "microsoft.com", 
    "apple.com", "amazon.com", "facebook.com", 
    "netflix.com", "github.com", "bankofamerica.com"
]

@mcp.tool()
def whois_lookup(domain: str) -> dict:
    """Look up WHOIS info for a domain to determine its age and registrar."""
    try:
        w = python_whois.whois(domain)
        creation = w.creation_date
        
        # WHOIS sometimes returns a list of dates
        if isinstance(creation, list):
            creation = creation[0]
            
        age_days = (datetime.now() - creation).days if creation else None
        
        registrar = w.registrar
        if isinstance(registrar, list):
            registrar = registrar[0]
            
        return {
            "domain": domain,
            "age_days": age_days,
            "registrar": registrar,
            "is_new": age_days < 30 if age_days is not None else None
        }
    except Exception as e:
        # Fail gracefully
        return {"domain": domain, "error": f"WHOIS lookup failed: {str(e)}"}

@mcp.tool()
def typosquatting_check(domain: str) -> dict:
    """Check if the domain is typosquatting a known brand using Levenshtein distance."""
    best_match = None
    best_score = 0
    
    # Clean domain
    domain = domain.lower().replace("www.", "")
    
    for brand in TOP_BRANDS:
        if len(domain) == 0 or len(brand) == 0:
            continue
            
        # Calculate similarity (1.0 means identical)
        max_len = max(len(domain), len(brand))
        sim = 1 - (distance(domain, brand) / max_len)
        
        # If highly similar but not exactly the same -> Typosquatting!
        if sim > best_score and sim > 0.75 and domain != brand:
            best_score = sim
            best_match = brand
            
    return {
        "domain": domain,
        "is_typosquatting": best_match is not None,
        "target_brand": best_match,
        "similarity": round(best_score, 2)
    }

@mcp.tool()
def url_heuristics(url: str) -> dict:
    """Analyze URL structure for suspicious phishing patterns."""
    flags = []
    
    # 1. URL too long
    if len(url) > 100: 
        flags.append("URL_TOO_LONG")
        
    try:
        parsed = urlparse(url)
        domain = parsed.netloc.lower()
        
        # 2. Uses IP address instead of domain name
        if re.match(r"^\d+\.\d+\.\d+\.\d+(:\d+)?$", domain): 
            flags.append("IP_INSTEAD_OF_DOMAIN")
            
        # 3. Too many subdomains
        if domain.count(".") > 3: 
            flags.append("TOO_MANY_SUBDOMAINS")
            
    except Exception:
        flags.append("MALFORMED_URL")
        
    # 4. Contains suspicious keywords
    keywords = ["login", "verify", "secure", "update", "confirm", "account", "banking"]
    url_lower = url.lower()
    for kw in keywords:
        if kw in url_lower: 
            flags.append(f"CONTAINS_{kw.upper()}")
            
    return {
        "url": url, 
        "flags": flags, 
        "flag_count": len(flags)
    }

if __name__ == "__main__":
    mcp.run()
