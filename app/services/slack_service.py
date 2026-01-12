from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError
from typing import Dict, Optional

class SlackService:
    def __init__(self, bot_token: str):
        self.client = WebClient(token=bot_token)
    
    def send_message(self, channel: str, text: str, blocks: Optional[list] = None) -> bool:
        """Slack 채널에 메시지 전송"""
        try:
            response = self.client.chat_postMessage(
                channel=channel,
                text=text,
                blocks=blocks
            )
            return response['ok']
        except SlackApiError as e:
            print(f"Error sending message: {e.response['error']}")
            return False
    
    def format_gmail_message(self, email_data: Dict) -> Dict:
        """Gmail 메시지를 Slack 포맷으로 변환"""
        blocks = [
            {
                "type": "header",
                "text": {
                    "type": "plain_text",
                    "text": f"📧 New Email: {email_data.get('subject', 'No Subject')}"
                }
            },
            {
                "type": "section",
                "fields": [
                    {
                        "type": "mrkdwn",
                        "text": f"*From:*\\n{email_data.get('sender', 'Unknown')}"
                    },
                    {
                        "type": "mrkdwn",
                        "text": f"*Date:*\\n{email_data.get('date', 'Unknown')}"
                    }
                ]
            },
            {
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"*Message:*\\n{email_data.get('snippet', '')[:500]}"
                }
            },
            {
                "type": "divider"
            }
        ]
        
        return {
            "text": f"New email from {email_data.get('sender')}",
            "blocks": blocks
        }
    
    def send_gmail_notification(self, channel: str, email_data: Dict) -> bool:
        """Gmail 알림을 Slack으로 전송"""
        formatted = self.format_gmail_message(email_data)
        return self.send_message(
            channel=channel,
            text=formatted['text'],
            blocks=formatted['blocks']
        )