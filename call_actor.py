import os
from apify_client import ApifyClient

token = os.environ.get("APIFY_TOKEN")
username = os.environ.get("APIFY_ACTOR_OWNER", "oriented_dot")
if not token:
    raise SystemExit("Please set APIFY_TOKEN environment variable.")

client = ApifyClient(token)
run = client.actor(f"{username}/saas-pricing-changelog-monitor").call(
    run_input={
        "urls": [
            "https://apify.com/pricing",
            "https://developers.cloudflare.com/workers-ai/platform/pricing/",
            "https://linear.app/changelog",
        ],
        "stateStoreName": "competitors-watch-demo",
        "emitUnchanged": False,
        "includeFullText": False,
    }
)
for item in client.dataset(run["defaultDatasetId"]).iterate_items():
    print(f"[{item['changeType']}] changed={item['changed']} | {item['url']} | {item['diffSummary']}")
