import httpx

from app.config import get_settings


class AiService:
    async def generate(self, question: str, history: list[dict], passages: list[dict]) -> dict:
        history_text = "\n".join(f"{item['sender']}: {item['content']}" for item in history[-8:])
        system = (
            "You are ITAssist, a friendly workplace IT helpdesk agent. Reply naturally and professionally, "
            "one concise step at a time. Understand the conversation context and answer the employee's latest "
            "question directly. Ask only for the missing details needed to help: app or device, exact error, "
            "whether coworkers are affected, when it started, and what has already been tried. Never claim to "
            "perform actions on the employee's device. Never ask for passwords, recovery codes, MFA codes, or "
            "other secrets. For suspicious email or suspected account compromise, recommend the approved "
            "security-reporting channel and human support. Do not claim there is a company-wide outage without "
            "verified status information. If the issue needs manual access or a system change, explain that and "
            "recommend human support."
        )
        prompt = f"{system}\n\nConversation:\n{history_text}\n\nEmployee question:\n{question}"

        settings = get_settings()
        if settings.gemini_api_key:
            try:
                url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3-flash-preview:generateContent"
                async with httpx.AsyncClient(timeout=20) as client:
                    response = await client.post(url, params={"key": settings.gemini_api_key}, json={"contents": [{"parts": [{"text": prompt}]}]})
                    response.raise_for_status()
                    data = response.json()
                    text = data["candidates"][0]["content"]["parts"][0]["text"]
                    return {"answer": text, "sources": passages}
            except httpx.HTTPStatusError:
                return self._provider_error(question, passages, history)
            except Exception:
                return self._provider_error(question, passages, history)

        return self._fallback(question, passages, history)

    def _provider_error(
        self,
        question: str,
        passages: list[dict],
        history: list[dict] | None = None,
    ) -> dict:
        return self._fallback(question, passages, history)

    def _fallback(self, question: str, passages: list[dict], history: list[dict] | None = None) -> dict:
        lowered = question.lower()
        conversation_text = " ".join(
            item["content"].lower()
            for item in (history or [])
        )
        combined_context = f"{conversation_text} {lowered}"
        if any(word in lowered for word in ("hi", "hello", "hey", "good morning", "good afternoon", "my name is")):
            answer = (
                "Hi! I'm ITAssist, your workplace IT support assistant. "
                "Tell me which app, device, or technical issue you're dealing with, "
                "and I’ll help you troubleshoot it or connect you with human support."
            )
        elif any(word in lowered for word in ("suspicious", "phishing", "malicious", "compromised", "hacked", "account compromise", "spam", "junk email")):
            answer = (
                "For a suspicious email or possible account compromise:\n\n"
                "1. Do not click links, open unexpected attachments, or enter any credentials on an unfamiliar page.\n"
                "2. Do not share passwords, recovery codes, or one-time passcodes in this chat.\n"
                "3. Report the message through your organization's approved security-reporting channel.\n"
                "4. If an account may be compromised, request human IT or security support immediately.\n\n"
                "If you need to create a support request, include the application, approximate time, and what you noticed without including secrets."
            )
        elif any(word in lowered for word in ("wifi", "wireless", "network", "internet", "vpn")):
                answer = self._network_triage(combined_context)
        elif any(word in lowered for word in ("login", "password", "account", "email")):
                answer = self._access_triage(combined_context)
        elif any(word in lowered for word in ("software", "install", "application", "app", "download", "microsoft")):
                answer = self._application_triage(combined_context)
        elif any(word in lowered for word in ("printer", "printing", "scan", "scanner")):
                answer = "For a printer or scanner issue:\n\n1. Check the power, cable or network connection, paper, and toner or ink level.\n2. Confirm that the correct printer is selected.\n3. Remove and re-add the printer through your device settings if you are authorized to do so.\n4. Record the exact printer model and error message before requesting support.\n\nDid this resolve the issue?"
        elif any(word in lowered for word in ("hardware", "laptop", "computer", "device", "screen", "keyboard", "mouse")):
                answer = "For a basic hardware issue:\n\n1. Restart the device and check for visible cable or power problems.\n2. Note the exact device model and any error message.\n3. Avoid opening the device or removing internal parts.\n4. Request human support for diagnosis or replacement.\n\nDid this resolve the issue?"
        else:
            answer = (
                "I can help with that. Please share the app or device involved, the exact error or behavior, "
                "when it started, and what you have already tried. If the issue requires account, security, or "
                "system access that I cannot safely change, I’ll guide you to the right human support."
            )

        return {"answer": answer, "sources": passages}

    @staticmethod
    def _network_triage(context: str) -> str:
        if any(word in context for word in ("coworker", "colleague", "everyone", "multiple devices", "team")):
            return (
                "Please confirm whether the issue affects only your device or multiple coworkers. "
                "If multiple people are affected, I cannot confirm a company-wide outage without verified status information; "
                "request human support and report the affected location, network, and start time.\n\n"
                "If only your device is affected, share the exact error and what you have already tried."
            )
        if "only me" in context or "only my" in context:
            if any(word in context for word in ("tried", "already", "restart", "restarted", "reconnect")):
                return (
                    "Since the issue appears to affect only your device and you have already tried a restart or reconnect, "
                    "check the exact network error, selected network name, and whether the issue occurs on another network. "
                    "If it continues, request human support and include the device type and exact error."
                )
            return (
                "Since the issue appears to affect only your device, share the exact error and what you have already tried. "
                "Then I can give a more specific next step."
            )
        return (
            "To troubleshoot this accurately, please share:\n\n"
            "1. The device and network or VPN application involved.\n"
            "2. The exact error message, if one appears.\n"
            "3. Whether only you or multiple coworkers are affected.\n"
            "4. When it started and what you have already tried.\n\n"
            "I will not assume a company-wide outage without verified status information."
        )

    @staticmethod
    def _access_triage(lowered: str) -> str:
        if "mfa" in lowered or "authenticator" in lowered:
            return (
                "Please share the application you are signing into, the exact error, and whether the issue began today or after a device/account change. "
                "Do not share your password, recovery code, or one-time passcode.\n\n"
                "If access remains blocked, request human support for identity or account recovery."
            )
        return (
            "To help with account access, please share:\n\n"
            "1. The application or service you are trying to access.\n"
            "2. The exact error shown on the sign-in page.\n"
            "3. Whether MFA or an authenticator prompt is involved.\n"
            "4. When the issue started and what you have already tried.\n\n"
            "Never share passwords, recovery codes, or one-time passcodes."
        )

    @staticmethod
    def _application_triage(lowered: str) -> str:
        if "microsoft" in lowered or "download" in lowered:
            return (
                "To download Microsoft software safely:\n\n"
                "1. Identify the exact product, such as Microsoft 365, Teams, OneDrive, Edge, or Windows.\n"
                "2. Use the official Microsoft download page or your organization's approved software portal.\n"
                "3. Check whether the product requires a license or manager approval.\n"
                "4. If an error appears, note the exact product name, version, and error message.\n\n"
                "Do not use third-party download websites. If the organization requires approval or the download fails, request human support."
            )
        return (
            "Please share the approved application name, exact error or behavior, device operating system, "
            "when it started, and what you have already tried. If this is a software or license request, "
            "also include whether manager approval is required.\n\n"
            "Do not download software from unknown sources. If the issue remains, request human support."
        )
