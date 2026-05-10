import os
import requests
from dotenv import load_dotenv

load_dotenv()


def send_discord_alert(data: dict):
    webhook_url = os.getenv("DISCORD_WEBHOOK_URL")

    if not webhook_url:
        print("No Discord webhook URL found")
        return

    # สี embed
    # failed = red
    # success = green
    color = 15158332 if data["status"].lower() == "failed" else 3066993

    payload = {
        "embeds": [
            {
                "title": "🚨 CI/CD Build Alert",
                "color": color,
                "fields": [
                    {
                        "name": "Repository",
                        "value": data["repository"],
                        "inline": True
                    },
                    {
                        "name": "Branch",
                        "value": data["branch"],
                        "inline": True
                    },
                    {
                        "name": "Commit",
                        "value": data["commit"],
                        "inline": True
                    },
                    {
                        "name": "Author",
                        "value": data["author"],
                        "inline": True
                    },
                    {
                        "name": "Status",
                        "value": data["status"],
                        "inline": True
                    },
                    {
                        "name": "Reason",
                        "value": data["reason"],
                        "inline": False
                    }
                ]
            }
        ]
    }

    response = requests.post(webhook_url, json=payload)

    if response.status_code in [200, 204]:
        print("Discord notification sent")
    else:
        print("Discord Error:", response.status_code, response.text)