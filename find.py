import os
import re
import wikidot

USERNAME = os.environ.get("WIKIDOT_USERNAME")
PASSWORD = os.environ.get("WIKIDOT_PASSWORD")

if not USERNAME or not PASSWORD:
    raise Exception("Missing credentials.")

KEYWORDS = ["1 day", "a day", "one day"]

PATTERNS = [re.compile(re.escape(k), re.IGNORECASE) for k in KEYWORDS]

with wikidot.Client(username=USERNAME, password=PASSWORD) as client:
    site = client.site.get("outrooms-wiki")
    pages = site.pages.search()

    for page in pages:
        try:
            source = page.source.wiki_text
            for pattern in PATTERNS:
                if pattern.search(source):
                    print(f"FOUND: {page.fullname} ({pattern.pattern})")
        except Exception as e:
            print(f"Error on {page.fullname}: {e}")
