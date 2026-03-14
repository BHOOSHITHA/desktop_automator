# Desktop Automator Walkthrough

This document outlines some key configurations and bug fixes applied to the `desktop_automator` project to help new developers get up to speed.

## LLM Configuration
The project uses the Google Gemini API for its natural language parsing capabilities.

Specifically, it is configured to use the **`gemini-2.5-flash`** model.

*   **Location:** This configuration can be found in `reasoning/llm_parser.py` within the `LLMParser` class initialization logic.
*   **Setup:** Ensure you have your `GOOGLE_API_KEY` configured in the `.env` file at the root of the project to allow the parser to communicate with the Gemini service.

## Browser Automation & CAPTCHA Bypass
The project uses `playwright` for automated web browsing tasks (like performing Google searches). However, default Playwright automation flags often trigger CAPTCHAs (bot detection) on sites like Google.

### The Fix
To circumvent this, the `WebRouter` execution logic was updated:
*   **Location:** `execution/web_router.py` -> `WebRouter.execute()` method.
*   **Changes Made:**
    1.  **Browser Engine:** Switched from the default Chromium binary to using the system's Microsoft Edge installation (`channel="msedge"`). Edge's fingerprint is less commonly associated with basic automation scripts compared to plain Chromium.
    2.  **Automation Flags:** Added arguments to explicitly disable Blink's automation controller (`args=["--disable-blink-features=AutomationControlled"]`).

```python
# execution/web_router.py (Snippet of the fix)
browser = p.chromium.launch(
    headless=False,
    channel="msedge", # Use Microsoft Edge Engine
    args=["--disable-blink-features=AutomationControlled"] # Suppress automation flags
)
```

By implementing these changes, automated web interactions (like `Search for weather in Paris`) are much less likely to immediately trigger a Google reCAPTCHA.
