# Pay-to-be-featured publishers: Sieve
# For: Stalwart, Dovecot (Pigeonhole), Fastmail and other Sieve servers
# Source: https://github.com/glitch-in-the-box/pay-to-be-featured-publishers (generated from domains.txt, do not edit)
# Domains: 16. Each entry covers its subdomains.

# Marks the message read and files it in Archive. Change the folder name if yours differs.

require ["fileinto", "imap4flags"];

if address :domain :matches "from" [
        "apacciooutlook.com",
        "*.apacciooutlook.com",
        "asiabusinessoutlook.com",
        "*.asiabusinessoutlook.com",
        "businesstalkmagazine.com",
        "*.businesstalkmagazine.com",
        "ceoinsightsasia.com",
        "*.ceoinsightsasia.com",
        "ceoinsightsindia.com",
        "*.ceoinsightsindia.com",
        "cioadvisorapac.com",
        "*.cioadvisorapac.com",
        "cioapplications.com",
        "*.cioapplications.com",
        "cioreview.com",
        "*.cioreview.com",
        "cioreviewindia.com",
        "*.cioreviewindia.com",
        "cioviews.com",
        "*.cioviews.com",
        "industryera.com",
        "*.industryera.com",
        "martechoutlook.com",
        "*.martechoutlook.com",
        "mytechmag.com",
        "*.mytechmag.com",
        "primeinsights.in",
        "*.primeinsights.in",
        "thebusinessfame.com",
        "*.thebusinessfame.com",
        "thesiliconreview.com",
        "*.thesiliconreview.com"
    ] {
    addflag "\\Seen";
    fileinto "Archive";
    stop;
}
