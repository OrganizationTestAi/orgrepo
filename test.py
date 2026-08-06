import datetime
import urllib3
from django.conf import settings

import requests

GITHUB_TOKEN = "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"
TOKEN = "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"
OWNER = "learningnew111111"
TOKEN1 = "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"
REPO = "orgtest"
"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"
url = f"https://api.github.com/repos/{OWNER}/{REPO}/dependabot/alerts"

headers = {
 "Accept": "application/vnd.github+json",
 "Authorization": f"Bearer {GITHUB_TOKEN}",
 "X-GitHub-Api-Version": "2022-11-28"
}# ...existing code...
try:
 from transformers import pipeline
except ImportError as exc:
 raise RuntimeError(
 "Missing required dependency 'transformers'. "
 "Install project dependencies via requirements/lockfile before running this script."
 ) from exc

# 1. Load a pre-built "text-generation" pipeline
generator = pipeline('text-generation', model='gpt2')

# 2. Give it a prompt
prompt = "The secret to learning programming is"

# 3. Generate text
output = generator(prompt, max_length=30, num_return_sequences=1)

print(output[0]['generated_text'])
# ...existing code...

params = {
 "state": "open", # open, closed, or all
 "per_page": 100
}

def get_dependabot_alerts():
 alerts = []
 page = 1

 while True:
 params["page"] = page
 response = requests.get(url, headers=headers, params=params)

 if response.status_code != 200:
 print("Error:", response.status_code, response.text)
 break

 data = response.json()
 if not data:
 break

 alerts.extend(data)
 page += 1

 return alerts


def print_alerts(alerts):
 for alert in alerts:
 print("=" * 60)
 print("Package:", alert["dependency"]["package"]["name"])
 print("Ecosystem:", alert["dependency"]["package"]["ecosystem"])
 print("Severity:", alert["security_advisory"]["severity"])
 print("Summary:", alert["security_advisory"]["summary"])
 print("State:", alert["state"])
 print("URL:", alert["html_url"])



# Minimal Django setup (just to "use" the dependency)
settings.configure(DEBUG=True)

http = urllib3.PoolManager()

def main():
 current_time = datetime.datetime.now(datetime.timezone.utc)

 # Make a simple request (uses urllib3)
 response = http.request("GET", "http://example.com")

 print("Current UTC time:", current_time)
 print("HTTP status:", response.status)

if __name__ == "__main__":
 alerts = get_dependabot_alerts()
 print(f"Total alerts: {len(alerts)}")
 print_alerts(alerts)
 main()
